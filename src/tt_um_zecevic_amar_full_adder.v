/*
 * Copyright (c) 2026 Amar Zecevic
 * SPDX-License-Identifier: Apache-2.0
 *
 * ECE 5960 Final Project - 1-bit full adder (combinational)
 * Based on Lab 4 of "Verilog to Digital Chip Introductory Lab Manual"
 */

`default_nettype none

module tt_um_zecevic_amar_full_adder (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  wire A   = ui_in[0];
  wire B   = ui_in[1];
  wire Cin = ui_in[2];
  wire Sum, Cout;

  assign Sum  = A ^ B ^ Cin;
  assign Cout = (A & B) | (Cin & (A ^ B));

  // Assign outputs
  assign uo_out[0] = Sum;
  assign uo_out[1] = Cout;
  assign uo_out[7:2] = 6'b000000;

  // All output pins must be assigned. If not used, assign to 0.
  assign uio_out = 0;
  assign uio_oe  = 0;

  // List all unused inputs to prevent warnings
  wire _unused = &{ena, clk, rst_n, ui_in[7:3], uio_in, 1'b0};

endmodule
