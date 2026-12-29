// Motor Test Rig: bench fixture for a small 42 mm BLDC motor.
// Parametric design with STL exports, ready to print or machine. Units are millimetres.
//
// The motor body sits in a split clamp sleeve between two bearing uprights.
// The sleeve pivots on trunnions at the motor axis. A torque arm bolted to the
// sleeve presses on a bar load cell, so the load cell reads reaction torque
// while the shaft spins a light load or runs free.
//
// Printed parts: base, upright (x2), cradle, torque arm, load cell bracket,
// driver board mount and sensor bracket. Motor, load cell, driver board and
// shaft hardware are shown in the assembly render only.
//
// OpenSCAD customizer: choose "part" to inspect a single printed part.
// Export: openscad -o cad/motor_test_rig.stl -D 'part="fixture"' cad/motor_test_rig.scad

/* [Part] */
part = "assembly"; // [assembly,fixture,base,upright,cradle,torque_arm,load_cell_bracket,driver_mount,sensor_bracket,reference]
show_reference = true;

$fn = 48;

// ---- printed parts ---------------------------------------------------------

module base_plate() {
  difference() {
    hull() {
      for (x = [10, 240], y = [10, 150])
        translate([x, y, 0]) cylinder(r = 10, h = 8);
    }
    // M5 bench mounting holes
    for (x = [18, 232], y = [18, 142])
      translate([x, y, -1]) cylinder(d = 5.4, h = 12);
  }
}

// One upright bearing post. Origin is the pivot plane on the base.
// The pivot axis is at y = 76, z = 54.
module upright() {
  difference() {
    union() {
      // vertical plate
      translate([-3, 54, 8]) cube([6, 44, 66]);
      // foot on the base
      translate([-15, 48, 8]) cube([30, 52, 6]);
      // rounded top around the trunnion bore
      translate([0, 76, 54]) rotate([0, 90, 0]) cylinder(r = 20, h = 6, center = true);
      // gusset rib behind the plate
      translate([0, 80, 0]) rotate([90, 0, 0]) linear_extrude(height = 8)
        polygon(points = [[-3, 14], [-18, 14], [-3, 52]]);
    }
    // trunnion bore, 21 mm for a printed bushing or a 20 mm bearing
    translate([-8, 76, 54]) rotate([0, 90, 0]) cylinder(d = 21, h = 16);
    // foot screws
    for (yy = [56, 96])
      translate([-10, yy, 7]) cylinder(d = 4.6, h = 10);
  }
}

module cradle() {
  difference() {
    union() {
      // split clamp sleeve around the 42 mm motor body
      translate([79, 76, 54]) rotate([0, 90, 0]) cylinder(r = 28, h = 46);
      // trunnions into the two uprights
      translate([66, 76, 54]) rotate([0, 90, 0]) cylinder(r = 10, h = 13);
      translate([125, 76, 54]) rotate([0, 90, 0]) cylinder(r = 10, h = 11);
      // clamp ears on top, either side of the slit
      translate([88, 62, 80]) cube([16, 12, 10]);
      translate([88, 78, 80]) cube([16, 12, 10]);
      // mounting boss for the torque arm on the -Y side
      translate([87, 41, 45]) cube([18, 8, 18]);
    }
    // motor bore
    translate([77, 76, 54]) rotate([0, 90, 0]) cylinder(d = 42, h = 50);
    // clearance bore through the right trunnion for the motor shaft
    translate([123, 76, 54]) rotate([0, 90, 0]) cylinder(d = 8, h = 15);
    // clamp slit
    translate([84, 75, 54]) cube([24, 2, 40]);
    // clamp bolt through both ears
    translate([96, 96, 85]) rotate([90, 0, 0]) cylinder(d = 4.4, h = 40);
    // two M4 holes for the torque arm
    for (xx = [92, 100])
      translate([xx, 46, 54]) rotate([90, 0, 0]) cylinder(d = 4.4, h = 12, center = true);
  }
}

module torque_arm() {
  difference() {
    union() {
      // root block bolted to the cradle boss
      translate([88, 42, 44]) cube([16, 8, 20]);
      // arm bar from the shaft axis out to the load cell
      translate([92, 16, 50]) cube([8, 34, 8]);
      // contact pad onto the top of the load cell
      translate([96, 24, 42]) cylinder(d = 10, h = 8);
    }
    for (xx = [92, 100])
      translate([xx, 46, 54]) rotate([90, 0, 0]) cylinder(d = 4.4, h = 10, center = true);
  }
}

module load_cell_bracket() {
  difference() {
    union() {
      // foot on the base
      translate([136, 8, 8]) cube([20, 34, 6]);
      // post at the fixed end of the load cell
      translate([145, 10, 8]) cube([6, 30, 44]);
      // top clamp over the fixed end of the load cell
      translate([128, 12, 42]) cube([23, 28, 8]);
    }
    // foot screws
    for (yy = [14, 34])
      translate([143, yy, 7]) cylinder(d = 4.6, h = 10);
    // M4 clamp screws into the load cell fixed end
    for (xx = [134, 144])
      translate([xx, 26, 40]) cylinder(d = 4.4, h = 14);
  }
}

module driver_mount() {
  difference() {
    union() {
      // raised plate under the driver board
      translate([120, 108, 24]) cube([90, 50, 4]);
      // four posts
      for (xx = [124, 206], yy = [112, 154])
        translate([xx, yy, 8]) cylinder(d = 10, h = 16);
    }
    // M3 board mounting holes
    for (xx = [130, 200], yy = [115, 151])
      translate([xx, yy, 22]) cylinder(d = 3.4, h = 10);
    // cooling opening
    translate([137, 122, 22]) cube([56, 22, 8]);
  }
}

module sensor_bracket() {
  difference() {
    union() {
      // foot on the base
      translate([156, 98, 8]) cube([20, 18, 6]);
      // post
      translate([164, 98, 8]) cube([8, 10, 52]);
      // arm to the sensor head
      translate([162, 86, 48]) cube([12, 16, 12]);
      // sensor head facing the reflective marker on the shaft
      translate([161, 82, 47]) cube([14, 10, 14]);
    }
    // foot screw
    translate([166, 107, 7]) cylinder(d = 4.6, h = 10);
    // lens opening facing -Y
    translate([168, 85, 54]) rotate([90, 0, 0]) cylinder(d = 8, h = 12);
    // M3 sensor screw across the head
    translate([158, 87, 54]) rotate([0, 90, 0]) cylinder(d = 3.4, h = 20);
  }
}

// ---- reference hardware (render only) --------------------------------------

module motor_ref() {
  // 42 mm BLDC body and shaft
  translate([80, 76, 54]) rotate([0, 90, 0]) cylinder(d = 42, h = 44);
  translate([80, 76, 54]) rotate([0, 90, 0]) cylinder(d = 44, h = 3); // rear flange
  translate([124, 76, 54]) rotate([0, 90, 0]) cylinder(d = 5, h = 62);
  // reflective marker ring and light load hub
  translate([165, 76, 54]) rotate([0, 90, 0]) cylinder(d = 10, h = 6);
  translate([176, 76, 54]) rotate([0, 90, 0]) cylinder(d = 18, h = 10);
}

module load_cell_ref() {
  // 72 x 12 x 12 mm bar load cell
  translate([78, 20, 30]) cube([72, 12, 12]);
}

module driver_board_ref() {
  // board outline and terminal blocks
  translate([126, 111, 28]) cube([78, 42, 1.6]);
  translate([132, 132, 29.6]) cube([26, 18, 10]);
  translate([176, 138, 29.6]) cube([22, 10, 8]);
  translate([178, 116, 29.6]) cube([18, 10, 6]);
}

// ---- assembly --------------------------------------------------------------

module fixture() {
  color("#d9d4c7") base_plate();
  color("#3d6da6") {
    translate([63, 0, 0]) upright();
    translate([139, 0, 0]) mirror([1, 0, 0]) upright();
  }
  color("#c45b37") cradle();
  color("#e0a43a") torque_arm();
  color("#7a8c9e") load_cell_bracket();
  color("#4b7a52") driver_mount();
  color("#9858a4") sensor_bracket();
}

module reference() {
  color("#8b939c") motor_ref();
  color("#c4c9ce") load_cell_ref();
  color("#1c5842") driver_board_ref();
}

if (part == "assembly") {
  fixture();
  if (show_reference) reference();
} else if (part == "fixture") {
  fixture();
} else if (part == "base") {
  base_plate();
} else if (part == "upright") {
  upright();
} else if (part == "cradle") {
  cradle();
} else if (part == "torque_arm") {
  torque_arm();
} else if (part == "load_cell_bracket") {
  load_cell_bracket();
} else if (part == "driver_mount") {
  driver_mount();
} else if (part == "sensor_bracket") {
  sensor_bracket();
} else if (part == "reference") {
  reference();
}
