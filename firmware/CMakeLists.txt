# COMEL - firmware do Commodore 64 para a placa COMEL
#
#   bash scripts/deps.sh            # baixa pico-sdk 2.2.0 e Pico-PIO-USB em deps/
#
#   Raspberry Pi Pico 2 (RP2350) - padrão:
#     cmake -B build -G Ninja && cmake --build build                 -> build/comel.uf2
#   Raspberry Pi Pico (RP2040) - mesmo encaixe, mesmos pinos:
#     cmake -B build-rp2040 -G Ninja -DCOMEL_CHIP=rp2040 && cmake --build build-rp2040
#                                                                    -> build-rp2040/comel-rp2040.uf2
#   Com as ROMs do seu próprio C64 embutidas (uso pessoal, NÃO publique o .uf2 gerado):
#     cmake -B build-roms -G Ninja -DCOMEL_CHIP=rp2040 -DCOMEL_ROMS=/pasta/com/as/roms && cmake --build build-roms
#                                                                    -> build-roms/comel-rp2040-roms-proprias.uf2
cmake_minimum_required(VERSION 3.13)

set(COMEL_CHIP "rp2350" CACHE STRING "Chip do Pico: rp2350 (Pico 2) ou rp2040 (Pico)")
set_property(CACHE COMEL_CHIP PROPERTY STRINGS rp2350 rp2040)
if(COMEL_CHIP STREQUAL "rp2040")
    set(PICO_PLATFORM rp2040)
    set(PICO_BOARD pico)
    set(COMEL_TARGET comel-rp2040)
else()
    set(PICO_PLATFORM rp2350-arm-s)
    set(PICO_BOARD pico2)
    set(COMEL_TARGET comel)
endif()

# ROMs próprias: pasta com basic.bin (8 KiB), kernal.bin (8 KiB) e chargen.bin (4 KiB) do seu C64.
# Elas entram no lugar das Open ROMs e o .uf2 passa a ter código da Commodore: é só para o seu Pico.
set(COMEL_ROMS "" CACHE PATH "Pasta com basic.bin, kernal.bin e chargen.bin próprios (vazio = Open ROMs)")
if(COMEL_ROMS)
    set(COMEL_TARGET ${COMEL_TARGET}-roms-proprias)
endif()

if(NOT DEFINED PICO_SDK_PATH AND NOT DEFINED ENV{PICO_SDK_PATH})
    set(PICO_SDK_PATH ${CMAKE_CURRENT_LIST_DIR}/deps/pico-sdk)
endif()
if(NOT DEFINED PICO_PIO_USB_PATH)
    set(PICO_PIO_USB_PATH ${CMAKE_CURRENT_LIST_DIR}/deps/Pico-PIO-USB)
endif()

include(pico_sdk_import.cmake)
project(comel C CXX ASM)
set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)
pico_sdk_init()

# Open ROMs (LGPL-3+) embutidas como arrays C
set(OPENROMS_H ${CMAKE_CURRENT_BINARY_DIR}/generated/openroms.h)
file(MAKE_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}/generated)
set(_roms "/* Gerado pelo CMake a partir de roms/openroms-*.bin (Open ROMs, MEGA65 — LGPL-3+) */\n#pragma once\n")
if(COMEL_ROMS)
    set(_roms "/* Gerado pelo CMake a partir das ROMs próprias em COMEL_ROMS - uso pessoal, não distribuir */\n#pragma once\n#define COMEL_ROMS_PROPRIAS 1\n")
endif()
set(_tam_basic 8192)
set(_tam_kernal 8192)
set(_tam_chargen 4096)
foreach(name basic kernal chargen)
    if(COMEL_ROMS)
        set(_arq ${COMEL_ROMS}/${name}.bin)
        if(NOT EXISTS ${_arq})
            message(FATAL_ERROR "COMEL_ROMS: falta ${_arq}")
        endif()
        file(SIZE ${_arq} _tam)
        if(NOT _tam EQUAL _tam_${name})
            message(FATAL_ERROR "COMEL_ROMS: ${name}.bin tem ${_tam} bytes, o certo é ${_tam_${name}}")
        endif()
    else()
        set(_arq ${CMAKE_CURRENT_LIST_DIR}/roms/openroms-${name}.bin)
    endif()
    file(READ ${_arq} _hex HEX)
    string(REGEX REPLACE "([0-9a-f][0-9a-f])" "0x\\1," _arr "${_hex}")
    string(APPEND _roms "static const unsigned char openroms_${name}[] = {${_arr}};\n")
endforeach()
file(WRITE ${OPENROMS_H}.tmp "${_roms}")
configure_file(${OPENROMS_H}.tmp ${OPENROMS_H} COPYONLY)

add_executable(${COMEL_TARGET}
    src/main.cpp
    src/comel_c64.cpp
    src/roms.cpp
    src/vga.c
    src/audio.c
    src/keyboard.c
    src/usb_host.c
    src/sdcard.c
    core/cpu.cpp
    core/cia1.cpp
    core/cia2.cpp
    core/pla.cpp
    core/vic.cpp
    core/timerutil.cpp
    core/reSID.cpp
    core/sid.cpp
    third_party/fatfs/source/ff.c
    third_party/fatfs/source/ffunicode.c
)

pico_generate_pio_header(${COMEL_TARGET} ${CMAKE_CURRENT_LIST_DIR}/src/vga.pio)

target_include_directories(${COMEL_TARGET} PRIVATE
    ${CMAKE_CURRENT_LIST_DIR}
    ${CMAKE_CURRENT_LIST_DIR}/src
    ${CMAKE_CURRENT_LIST_DIR}/config
    ${CMAKE_CURRENT_LIST_DIR}/core
    ${CMAKE_CURRENT_LIST_DIR}/third_party/fatfs/source
    ${CMAKE_CURRENT_BINARY_DIR}/generated
)

target_compile_definitions(${COMEL_TARGET} PRIVATE
    HAS_SND=1
    PAL=1
    KBD_LAYOUT=KBD_LAYOUT_ABNT2          # ou KBD_LAYOUT_US
    PICO_CLOCK_ADJUST_PERI_CLOCK_WITH_SYS_CLOCK=1
    PICO_STACK_SIZE=0x1000                # 4 KiB para cada núcleo
    PICO_CORE1_STACK_SIZE=0x1000
)

target_compile_options(${COMEL_TARGET} PRIVATE -O3 -Wno-unused-parameter -Wno-unused-variable -Wno-narrowing)

target_link_libraries(${COMEL_TARGET}
    pico_stdlib
    pico_multicore
    hardware_pio
    hardware_dma
    hardware_pwm
    hardware_spi
    tinyusb_host
    tinyusb_board
    tinyusb_pico_pio_usb
)

if(COMEL_CHIP STREQUAL "rp2040")
    # RP2040: 264 KiB de RAM não comportam código + dados; roda da flash (cache XIP)
    # e as rotinas críticas ficam na RAM: VGA/áudio via __not_in_flash_func, 6502 e VIC-II pelo
    # linker script config/rp2040/memmap_comel.ld
    target_compile_definitions(${COMEL_TARGET} PRIVATE COMEL_RP2040=1)
    pico_set_linker_script(${COMEL_TARGET} ${CMAKE_CURRENT_LIST_DIR}/config/rp2040/memmap_comel.ld)
    # Flash a 252 MHz: o divisor da SPI da flash é ajustado pelo boot2 (o estágio que configura o XIP antes do main).
    # Com o divisor padrão (2) a flash ficaria a 126 MHz e o Pico trava ao subir o clock. Com 4 ela fica a 63 MHz.
    # A definição precisa estar no alvo do boot2; no alvo do firmware ela não tem efeito.
    pico_define_boot_stage2(comel_boot2_rp2040 ${PICO_DEFAULT_BOOT_STAGE2_FILE})
    target_compile_definitions(comel_boot2_rp2040 PRIVATE PICO_FLASH_SPI_CLKDIV=4)
    pico_set_boot_stage2(${COMEL_TARGET} comel_boot2_rp2040)
else()
    # RP2350: roda tudo da RAM, o emulador não sofre com falhas do cache da flash
    pico_set_binary_type(${COMEL_TARGET} copy_to_ram)
endif()
pico_set_program_name(${COMEL_TARGET} "COMEL")
pico_set_program_description(${COMEL_TARGET} "Commodore 64 na placa COMEL (VGA, 2 x USB, SID)")
pico_set_program_url(${COMEL_TARGET} "https://github.com/aragonxpd154/comel-computer")
pico_add_extra_outputs(${COMEL_TARGET})

# Firmware de teste da VGA (barras coloridas e LED de diagnóstico) - tests/vga/teste_vga.c
if(COMEL_CHIP STREQUAL "rp2040")
    set(COMEL_TESTE_VGA comel-teste-vga-rp2040)
else()
    set(COMEL_TESTE_VGA comel-teste-vga)
endif()
add_executable(${COMEL_TESTE_VGA} tests/vga/teste_vga.c src/vga.c)
pico_generate_pio_header(${COMEL_TESTE_VGA} ${CMAKE_CURRENT_LIST_DIR}/src/vga.pio)
target_include_directories(${COMEL_TESTE_VGA} PRIVATE ${CMAKE_CURRENT_LIST_DIR} ${CMAKE_CURRENT_LIST_DIR}/src)
if(COMEL_CHIP STREQUAL "rp2040")
    target_compile_definitions(${COMEL_TESTE_VGA} PRIVATE COMEL_RP2040=1)
endif()
target_link_libraries(${COMEL_TESTE_VGA} pico_stdlib hardware_pio hardware_dma hardware_vreg)
pico_set_binary_type(${COMEL_TESTE_VGA} copy_to_ram)
pico_set_program_name(${COMEL_TESTE_VGA} "COMEL teste VGA")
pico_set_program_description(${COMEL_TESTE_VGA} "Barras coloridas na VGA e LED de diagnóstico, sem o emulador")
pico_add_extra_outputs(${COMEL_TESTE_VGA})
