/*
 * Single-piece base: fused under a floor tile and wall and printed as one STL.
 * Unlike a loose base, the middle is bridged by the tile above it, so any
 * point more than half an inch from solid gets a solid cube under it.
 */

/* [Base Tile Size] */
// How many squares on the X axis
x = 2; //[1,2,3,4,5,6,7,8]
// How many squares on the Y axis
y = 2; //[1,2,3,4,5,6,7,8]
// How tall is the tile in mm on the Z axis
HEIGHT = 6; // 6 is default

/* [Connection] */
// Clips sit between squares, snap magnets at the centre of each square. Pairs need x or y above 1.
CONNECTION = "openlock"; // [openlock,dragonlock,magnetic+snap,"openlock,magnetic+snap","dragonlock,magnetic+snap"]
// Size of hole for magnet. 6 works well for 5x3 disk magnets.
MAGNET_HOLE = 6; //.01
// Size of the insert slot for magnet. Measure your magnets with a caliper.
MAGNET_HEIGHT = 2.6; //.01

/* [Hidden] */
SQUARE_BASIS = "inch";
square_basis_number = 25.4;
PAIR = CONNECTION == "openlock,magnetic+snap" || CONNECTION == "dragonlock,magnetic+snap";
LOCK = CONNECTION == "magnetic+snap" ? "none" : CONNECTION[0] == "o" ? "openlock" : "dragonlock";
MAGNETS = CONNECTION == "magnetic+snap" || PAIR ? "snap_magnetic" : "none";
// A side one square long has one bay. OpenLOCK pairs clip there, like the loose bases. A dragonlock bay
// there would cut into the first magnet pocket on the long side, so dragonlock pairs put a magnet there.
PRIORITY = MAGNETS == "none" || CONNECTION == "openlock,magnetic+snap" ? "lock" : "magnets";
// With the magnet on the 1-long sides, dragonlock bays and snap pockets clear each other.
DRAGONLOCK_SNAP = "true";
assert(!PAIR || x > 1 || y > 1, "1x1 has one bay per side, so it can't hold both a clip and a magnet.");
// The floor tile closes the top of the bays, and the bays are bridged.
TOPLESS = "false";
SUPPORTS = "false";
DUAL = "false";
DRAGONLOCK_LONG_SIDE_BAYS = "false";
NOTCH = "false";
CENTER = "none";
// Furthest any point of the open middle may be from solid.
max_span = 12.7;

include <impl_square.scad>

// OpenLOCK clip bays at the joints between squares, leaving the centre bays of a loose
// openlock base solid. A side one square long has no joint, so its bay stays at the centre.
function bay_positions(n) = n == 1 ? [0.5] : [for (i = [1 : n-1]) i];

module openlock_joints_negative(x,y,square_basis) {
    for (i = bay_positions(y)) {
        translate([0,square_basis*i,0]) joint_connector_negative(y, height=HEIGHT);
        translate([square_basis*x,square_basis*i,0]) rotate([0,0,180]) joint_connector_negative(y, height=HEIGHT);
    }
    for (i = bay_positions(x)) {
        translate([square_basis*i,0,0]) rotate([0,0,90]) joint_connector_negative(x, height=HEIGHT);
        translate([square_basis*i,square_basis*y,0]) rotate([0,0,-90]) joint_connector_negative(x, height=HEIGHT);
    }
}

module base_single_piece(x,y,square_basis) {
    edge_width = square_basis/2;
    // plain_square_negative opens edge_width+1 in from each side.
    inner = [square_basis*x, square_basis*y] - 2*[1,1]*(edge_width+1);
    cube_size = inner - 2*[1,1]*max_span;
    difference() {
        union() {
            plain_square(x,y,square_basis,edge_width);
            connector_positive_square(x,y,square_basis,edge_width);
            if (cube_size[0] > 0 && cube_size[1] > 0) {
                translate([(square_basis*x-cube_size[0])/2, (square_basis*y-cube_size[1])/2, 0]) cube([cube_size[0], cube_size[1], HEIGHT]);
            }
        }
        if (LOCK == "openlock" && MAGNETS == "none") {
            openlock_joints_negative(x,y,square_basis);
        } else {
            connector_negative_square(x,y,square_basis,edge_width);
        }
    }
}

color("Grey") base_single_piece(x,y,square_basis_number);
