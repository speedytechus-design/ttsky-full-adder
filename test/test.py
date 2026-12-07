# SPDX-FileCopyrightText: © 2026 Amar Zecevic
# SPDX-License-Identifier: Apache-2.0
# cocotb testbench for the 1-bit full adder: checks all 8 rows of the truth table.

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Test project behavior: full truth table")

    for a in (0, 1):
        for b in (0, 1):
            for cin in (0, 1):
                # ui_in[0] = A, ui_in[1] = B, ui_in[2] = Cin
                dut.ui_in.value = a | (b << 1) | (cin << 2)
                await ClockCycles(dut.clk, 10)

                total = a + b + cin
                exp_sum, exp_cout = total & 1, total >> 1
                got_sum = int(dut.uo_out.value) & 1
                got_cout = (int(dut.uo_out.value) >> 1) & 1
                dut._log.info(f"A={a} B={b} Cin={cin} -> Sum={got_sum} Cout={got_cout}")
                assert got_sum == exp_sum, f"Sum wrong for A={a} B={b} Cin={cin}"
                assert got_cout == exp_cout, f"Cout wrong for A={a} B={b} Cin={cin}"

    dut._log.info("All 8 cases passed")
