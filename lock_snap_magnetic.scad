/*
 * Snap Magnet
 */

// Magnet Hole
// To determine the correct magnet hole needed for a cylindrical magnet to
// freely spin apply the Pythagorean theorem √(d²+h²) to the dimensions. For a
// standard 5x3 magnet that comes out to about 5.83. The magnet hole could never
// be smaller than 5.83 if you want to support polarity changes. Don't forget to
// account for printer tolerances too. Though this would be trivial to calculate
// for the user, we leave it to them to freely input as we shouldn't assume
// their specific situation or use case; such as uncommon base heights, magnets,
// printer settings, tolerances, etc. That being said, the snap magnet lock has
// been optimized for the most common use case; a standard 6mm base with a 5x3
// magnet. For these variables a 6mm magnet hole is perfect.

// Magnet Height
// To determine the correct magnet height, use a pair of calipers to measure the
// actual magnet's height. It is critical for the insert slot to be equal to the
// magnet height or the magnet could fall out or be impossible to snap in. I
// have found that most 5x3 magnets are actually 5x2.6, that slight inaccuracy
// could lead to issues. The insert slot has a pilot hole (square really) that
// is .5mm larger than the magnet height to help align the magnet before
// snapping them in. Once they are in, they should be nearly impossible to
// remove without cutting them out.
module snap_magnetic_positive(magnet_hole=6, height=6) {
    if (magnet_hole > 0) {
        translate([0,-(magnet_hole+2)/2,0]) cube([magnet_hole+2,magnet_hole+2,height]);
    }
}

// The chamber the magnet flips in.
module snap_magnetic_chamber(magnet_hole) {
    // A sphere allows the magnet to freely spin while keeping it from
    // traveling too far back towards the center of the base, where it
    // could end up closer to and connected to its own base magnets
    // rather than the magnets in the adjacent base.
    translate([magnet_hole/2,0,magnet_hole/2]) sphere(d = magnet_hole);

    // The cylinder provides a flat surface against the outside wall.
    // This also gives the magnet more travel room on the side you want
    // it to lock to.
    translate([0,0,magnet_hole/2]) rotate([0,90,0]) cylinder(h = magnet_hole/2, d = magnet_hole);
}

module snap_magnetic_negative(magnet_hole=6, magnet_height=2.6, height=6) {
    if (magnet_hole > 0) {
        // A shorter base leaves a vent wider than the magnet, so it is no longer captive.
        assert(height >= magnet_hole, "snap_magnetic needs HEIGHT >= MAGNET_HOLE");
        $fn=100;

        // Offset the whole model by 1 for base wall
        translate([1,0,0]) {
            snap_magnetic_chamber(magnet_hole);
            snap_magnetic_vent(magnet_hole, height);
            snap_magnetic_insert(magnet_hole, magnet_height);
        }
    }
}

// When the chamber reaches the top layer it would leave a skin too
// thin to print (or touch the top face, which is non-manifold), so
// cut what a slicer would leave open anyway: the chamber's
// footprint in the top layer, through the top. It's narrower than
// the magnet, so the magnet stays captive. Taller bases don't
// reach the chamber and keep a solid ceiling.
module snap_magnetic_vent(magnet_hole, height, slot=true, circle=true) {
    top_layer = .2;
    top_z = height - top_layer;
    if (top_z < magnet_hole) {
        // Half-width of the chamber (sphere and cylinder share radius and axis height) at top_z.
        w = sqrt(pow(magnet_hole/2, 2) - pow(top_z - magnet_hole/2, 2));
        translate([0,0,top_z]) linear_extrude(top_layer+.1) {
            if (slot) translate([0,-w]) square([magnet_hole/2, 2*w]);
            // Half a facet out of phase with the sphere: a footprint sliced from the sphere puts
            // every prism edge on a sphere edge, which the 2025+ CGAL/Manifold backends turn into
            // slivers and non-manifold edges.
            if (circle) translate([magnet_hole/2,0]) rotate(180/$fn) circle(r=w);
        }
    }
}

module snap_magnetic_insert(magnet_hole, magnet_height) {
    // Padding to break through bottom faces, stupid open scad face bleeding.
    bottom_pad = 1;

    // The insert hole should be exactly the same height as the magnet
    // so it can not fall out once it is snapped in.
    translate([0,-magnet_height/2,-bottom_pad]) cube([magnet_hole,magnet_height,(magnet_hole/2)+bottom_pad]);

    // The pilot hole makes the center of the insert hole slightly
    // larger to help guide the magnet into the chamber.
    pilot_hole_pad = .5;
    translate([(magnet_hole/2)-(magnet_height/2)-(pilot_hole_pad/2),-(magnet_height/2)-(pilot_hole_pad/2),-bottom_pad]) cube([magnet_height+pilot_hole_pad,magnet_height+pilot_hole_pad,(magnet_hole/2)+bottom_pad]);
}

// Hex corner: one chamber spanning the first magnet position on both edges that meet at the
// origin corner, so a single magnet serves either edge (the snap counterpart of flex_magnetic_hex).
module snap_magnetic_hex(square_basis, magnet_hole=6, magnet_height=2.6, height=6) {
    if (magnet_hole > 0) {
        assert(height >= magnet_hole, "snap_magnetic needs HEIGHT >= MAGNET_HOLE");
        $fn=100;
        // Hull only the spheres: their top-layer slice is the hull of the vent circles, so the
        // vent stays as narrow as a single snap's. Hulling whole chambers or vents widens it past the magnet.
        hull() snap_magnetic_hex_edges(square_basis) translate([magnet_hole/2,0,magnet_hole/2]) sphere(d = magnet_hole);
        hull() snap_magnetic_hex_edges(square_basis) snap_magnetic_vent(magnet_hole, height, slot=false);
        // Each end adds only what the hulls don't: a second sphere or vent circle on top of the hull's leaves slivers.
        snap_magnetic_hex_edges(square_basis) {
            translate([0,0,magnet_hole/2]) rotate([0,90,0]) cylinder(h = magnet_hole/2, d = magnet_hole);
            snap_magnetic_vent(magnet_hole, height, circle=false);
            snap_magnetic_insert(magnet_hole, magnet_height);
        }
    }
}

module snap_magnetic_hex_edges(square_basis) {
    translate([square_basis/2,0,0]) rotate([0,0,90]) translate([1,0,0]) children();
    rotate([0,0,-120]) mirror([1,0,0]) translate([square_basis/2,0,0]) rotate([0,0,90]) translate([1,0,0]) children();
}
