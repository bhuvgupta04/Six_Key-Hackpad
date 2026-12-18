// Six Key Hackpad — editable enclosure concept
// Provisional dimensions only. Not a STEP export or manufacturing-validated.
// Adjust all dimensions to the final PCB and exact switch/encoder datasheets.

$fn = 48;
pcb_w = 78;
pcb_h = 48;
wall = 2.4;
base_th = 3;
side_h = 10;
plate_th = 3;
switch_pitch = 19.05;
switch_cutout = 14.0; // verify chosen MX switch plate cutout
corner_r = 4;
screw_d = 2.2;
usb_cutout_w = 10;
usb_cutout_h = 4.5;
switch_x = [-switch_pitch, 0, switch_pitch];
encoder_x = 27;

module rounded_box(x,y,z,r) {
    hull() {
        for (sx=[-1,1], sy=[-1,1])
            translate([sx*(x/2-r), sy*(y/2-r), 0]) cylinder(h=z,r=r);
    }
}
module bottom_shell() {
    difference() {
        rounded_box(pcb_w+2*wall,pcb_h+2*wall,base_th+side_h,corner_r);
        translate([0,0,base_th]) rounded_box(pcb_w,pcb_h,side_h+0.2,max(1,corner_r-wall));
        for (x=[-pcb_w/2+5,pcb_w/2-5], y=[-pcb_h/2+5,pcb_h/2-5])
            translate([x,y,-0.1]) cylinder(h=base_th+side_h+0.2,d=screw_d);
        translate([0,pcb_h/2+wall-0.1,base_th+4])
            cube([usb_cutout_w,wall+1,usb_cutout_h],center=true);
    }
}
module top_plate() {
    difference() {
        rounded_box(pcb_w+2*wall,pcb_h+2*wall,plate_th,corner_r);
        for (x=switch_x) translate([x,-4,-0.1])
            cube([switch_cutout,switch_cutout,plate_th+0.2],center=true);
        translate([encoder_x,-4,-0.1]) cylinder(h=plate_th+0.2,d=7);
        for (x=[-pcb_w/2+5,pcb_w/2-5], y=[-pcb_h/2+5,pcb_h/2-5])
            translate([x,y,-0.1]) cylinder(h=plate_th+0.2,d=screw_d);
    }
}
color("dimgray") bottom_shell();
translate([0,0,base_th+side_h+2]) color("silver") top_plate();
