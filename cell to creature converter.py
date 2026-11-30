print('converts a .cll) file (in the same folder as this .py file; file should have .cll) to a .crt file, with cell parts replaced with equivalent creature parts')
cellname=str(input('input filename (no .cll)>>'))
creaturename=cellname+'.crt'
cellname=cellname+'.cll'
f = open(creaturename, "x") #makes new file
cell = open(cellname, encoding='utf-8')
tocrt = (cell.read())

#replaces model type from the cell to the creature one
tocrt = tocrt.replace("<modeltype>0xdfad9f51</modeltype>", "<modeltype>0x9ea3031a</modeltype>")
#replaces blocks
tocrt = tocrt.replace("<blockid>0x40616000", "<blockid>0x40626000") #@cell_rigblock to @creature_rigblock
tocrt = tocrt.replace("0xa1c47665</blockid>", "0x3a3c49a5</blockid>") #cl_mouth_filter_01 to ce_cell_mouth_filter_01
tocrt = tocrt.replace("0xa1c47666</blockid>", "0x3a3c49a6</blockid>") #cl_mouth_filter_02 to ce_cell_mouth_filter_02
tocrt = tocrt.replace("0xa1c47667</blockid>", "0x3a3c49a7</blockid>") #cl_mouth_filter_03 to ce_cell_mouth_filter_03
tocrt = tocrt.replace("0xa1c47660</blockid>", "0x3a3c49a0</blockid>") #cl_mouth_filter_04 to ce_cell_mouth_filter_04
tocrt = tocrt.replace("0x2494a723</blockid>", "0xfe534763</blockid>") #cl_mouth_jaw_01 to ce_cell_mouth_jaw_01
tocrt = tocrt.replace("0x2494a720</blockid>", "0xfe534760</blockid>") #cl_mouth_jaw_02 to ce_cell_mouth_jaw_02
tocrt = tocrt.replace("0x2494a721</blockid>", "0xfe534761</blockid>") #cl_mouth_jaw_03 to ce_cell_mouth_jaw_03
tocrt = tocrt.replace("0x2494a726</blockid>", "0xfe534766</blockid>") #cl_mouth_jaw_04 to ce_cell_mouth_jaw_04
tocrt = tocrt.replace("0x64028fe0</blockid>", "0x32ac9620</blockid>") #cl_mouth_poker_01 to ce_cell_mouth_poker_01
tocrt = tocrt.replace("0x64028fe3</blockid>", "0x32ac9623</blockid>") #cl_mouth_poker_02 to ce_cell_mouth_poker_02
tocrt = tocrt.replace("0x64028fe2</blockid>", "0x32ac9622</blockid>") #cl_mouth_poker_03 to ce_cell_mouth_poker_03
tocrt = tocrt.replace("0x64028fe5</blockid>", "0x32ac9625</blockid>") #cl_mouth_poker_04 to ce_cell_mouth_poker_04
tocrt = tocrt.replace("0xf11b08c9</blockid>", "0xc3481f89</blockid>") #cl_movement_cilia_01-symmetric to ce_cell_movement_cilia_01-symmetric
tocrt = tocrt.replace("0x2ea86bff</blockid>", "0x8de1493f</blockid>") #cl_movement_cilia_01 to ce_cell_movement_cilia_01
tocrt = tocrt.replace("0x9e09018a</blockid>", "0x54708e4a</blockid>") #cl_movement_cilia_02-symmetric to ce_cell_movement_cilia_02-symmetric
tocrt = tocrt.replace("0x2ea86bfc</blockid>", "0x8de1493c</blockid>") #cl_movement_cilia_02 to ce_cell_movement_cilia_02
tocrt = tocrt.replace("0xb0b9525b</blockid>", "0x1849ea1b</blockid>") #cl_movement_cilia_03-symmetric to ce_cell_movement_cilia_03-symmetric
tocrt = tocrt.replace("0x2ea86bfd</blockid>", "0x8de1493d</blockid>") #cl_movement_cilia_03 to ce_cell_movement_cilia_03
tocrt = tocrt.replace("0x12599fd4</blockid>", "0x1610ad94</blockid>") #cl_movement_cilia_04-symmetric to ce_cell_movement_cilia_04-symmetric
tocrt = tocrt.replace("0x2ea86bfa</blockid>", "0x8de1493a</blockid>") #cl_movement_cilia_04 to ce_cell_movement_cilia_04
tocrt = tocrt.replace("0x35916fdb</blockid>", "0x76ec6f1b</blockid>") #cl_movement_flagella_01 to ce_cell_movement_flagella_01
tocrt = tocrt.replace("0x35916fd8</blockid>", "0x76ec6f18</blockid>") #cl_movement_flagella_02 to ce_cell_movement_flagella_02
tocrt = tocrt.replace("0x7a6c3f3f</blockid>", "0xdef1c7ff</blockid>") #cl_movement_flagella_03-symmetric to ce_cell_movement_flagella_03-symmetric
tocrt = tocrt.replace("0x35916fd9</blockid>", "0x76ec6f19</blockid>") #cl_movement_flagella_03 to ce_cell_movement_flagella_03
tocrt = tocrt.replace("0x35916fde</blockid>", "0x76ec6f1e</blockid>") #cl_movement_flagella_04 to ce_cell_movement_flagella_04
tocrt = tocrt.replace("0x7dd30832</blockid>", "0x30e66572</blockid>") #cl_movement_jet_01 to ce_cell_movement_jet_01
tocrt = tocrt.replace("0x7dd30831</blockid>", "0x30e66571</blockid>") #cl_movement_jet_02 to ce_cell_movement_jet_02
tocrt = tocrt.replace("0x7dd30830</blockid>", "0x30e66570</blockid>") #cl_movement_jet_03 to ce_cell_movement_jet_03
tocrt = tocrt.replace("0x7dd30837</blockid>", "0x30e66577</blockid>") #cl_movement_jet_04 to ce_cell_movement_jet_04
tocrt = tocrt.replace("0x21c38321</blockid>", "0x7a9abee1</blockid>") #cl_sense_eye_01-center to ce_cell_sense_eye_01-center
tocrt = tocrt.replace("0x3824091b</blockid>", "0x02b3eddb</blockid>") #cl_sense_eye_01-symmetric to ce_cell_sense_eye_01-symmetric
tocrt = tocrt.replace("0x0a4ab03d</blockid>", "0xec3b4b7d</blockid>") #cl_sense_eye_01 to ce_cell_sense_eye_01
tocrt = tocrt.replace("0x6713ce5c</blockid>", "0xa918bd1c</blockid>") #cl_sense_eye_02-center to ce_cell_sense_eye_02-center
tocrt = tocrt.replace("0x026d3c30</blockid>", "0x7e262cf0</blockid>") #cl_sense_eye_02-symmetric to ce_cell_sense_eye_02-symmetric
tocrt = tocrt.replace("0x0a4ab03e</blockid>", "0xec3b4b7e</blockid>") #cl_sense_eye_02 to ce_cell_sense_eye_02
tocrt = tocrt.replace("0x2921a7a3</blockid>", "0x6b282a63</blockid>") #cl_sense_eye_03-center to ce_cell_sense_eye_03-center
tocrt = tocrt.replace("0xe3223e89</blockid>", "0x4315a449</blockid>") #cl_sense_eye_03-symmetric to ce_cell_sense_eye_03-symmetric
tocrt = tocrt.replace("0x0a4ab03f</blockid>", "0xec3b4b7f</blockid>") #cl_sense_eye_03 to ce_cell_sense_eye_03
tocrt = tocrt.replace("0xea1722c6</blockid>", "0xd363d486</blockid>") #cl_sense_eye_04-center to ce_cell_sense_eye_04-center
tocrt = tocrt.replace("0x5683c01e</blockid>", "0xbe830bde</blockid>") #cl_sense_eye_04-symmetric to ce_cell_sense_eye_04-symmetric
tocrt = tocrt.replace("0x0a4ab038</blockid>", "0xec3b4b78</blockid>") #cl_sense_eye_04 to ce_cell_sense_eye_04
tocrt = tocrt.replace("0xc15cfa84</blockid>", "0xd05c53a3</blockid>") #cl_vertebra to ce_vertebra
tocrt = tocrt.replace("0xbaaff974</blockid>", "0xb70894b4</blockid>") #cl_weapon_chemical_01 to ce_cell_weapon_chemical_01
tocrt = tocrt.replace("0xbaaff977</blockid>", "0xb70894b7</blockid>") #cl_weapon_chemical_02 to ce_cell_weapon_chemical_02
tocrt = tocrt.replace("0xbaaff976</blockid>", "0xb70894b6</blockid>") #cl_weapon_chemical_03 to ce_cell_weapon_chemical_03
tocrt = tocrt.replace("0xbaaff971</blockid>", "0xb70894b1</blockid>") #cl_weapon_chemical_04 to ce_cell_weapon_chemical_04
tocrt = tocrt.replace("0x2fc35736</blockid>", "0x4908e576</blockid>") #cl_weapon_electrical_01 to ce_cell_weapon_electrical_01
tocrt = tocrt.replace("0x2fc35735</blockid>", "0x4908e575</blockid>") #cl_weapon_electrical_02 to ce_cell_weapon_electrical_02
tocrt = tocrt.replace("0x2fc35734</blockid>", "0x4908e574</blockid>") #cl_weapon_electrical_03 to ce_cell_weapon_electrical_03
tocrt = tocrt.replace("0x2fc35733</blockid>", "0x4908e573</blockid>") #cl_weapon_electrical_04 to ce_cell_weapon_electrical_04
tocrt = tocrt.replace("0xd61a7c0c</blockid>", "0x5603eacc</blockid>") #cl_weapon_spike_01-symmetric to ce_cell_weapon_spike_01-symmetric
tocrt = tocrt.replace("0x5ac0a162</blockid>", "0x6fac70a2</blockid>") #cl_weapon_spike_01 to ce_cell_weapon_spike_01
tocrt = tocrt.replace("0x2a889977</blockid>", "0xc5744537</blockid>") #cl_weapon_spike_02-symmetric to ce_cell_weapon_spike_02-symmetric
tocrt = tocrt.replace("0x5ac0a161</blockid>", "0x6fac70a1</blockid>") #cl_weapon_spike_02 to ce_cell_weapon_spike_02
tocrt = tocrt.replace("0x3c049556</blockid>", "0x64c88e16</blockid>") #cl_weapon_spike_03-symmetric to ce_cell_weapon_spike_03-symmetric
tocrt = tocrt.replace("0x5ac0a160</blockid>", "0x6fac70a0</blockid>") #cl_weapon_spike_03 to ce_cell_weapon_spike_03
tocrt = tocrt.replace("0x5634ed21</blockid>", "0xf3df4ae1</blockid>") #cl_weapon_spike_04-symmetric to ce_cell_weapon_spike_04-symmetric
tocrt = tocrt.replace("0x5ac0a167</blockid>", "0x6fac70a7</blockid>") #cl_weapon_spike_04 to ce_cell_weapon_spike_04

#outputs the result
print(tocrt, file=f)