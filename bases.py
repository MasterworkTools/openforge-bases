#!/usr/bin/env python
import sys
import os
from pprint import pprint
from optparse import OptionParser
import sh

def make_folder(style, morphology, connection):
    path = "/".join([style, morphology, connection])
    sh.mkdir("-p", path)
    return path

def _connector_setting(args, connector_setting):
    if connector_setting:
        args.append("-D")
        args.append('LOCK="%s"' % connector_setting)
    else:
        args.append("-D")
        args.append('LOCK="none"')

def _magnet_setting(args, magnet_setting, magnet_priority, lock_priority="lock", no_magnet_hole=0):
    if magnet_setting:
        args.append("-D")
        args.append('MAGNETS="%s"' % magnet_setting)
        args.append("-D")
        args.append("MAGNET_HOLE=6")
        args.append("-D")
        args.append('PRIORITY="%s"' % magnet_priority)
    else:
        args.append("-D")
        args.append('MAGNETS="none"')
        args.append("-D")
        args.append("MAGNET_HOLE=%s" % no_magnet_hole)
        args.append("-D")
        args.append('PRIORITY="%s"' % lock_priority)

def run_openscad_risers(filename, scad, x, y, z, lock, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("x=%s" % x)
    args.append("-D")
    args.append("y=%s" % y)
    args.append("-D")
    args.append("z=%s" % z)
    args.append("-D")
    args.append('LOCK="%s"' % lock)
    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)


def run_openscad_large_curved(filename, scad, x, y, magnet_priority, large, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("x=%s" % x)
    args.append("-D")
    args.append("y=%s" % y)
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    _magnet_setting(args, magnet_setting, magnet_priority)

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])

    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])

    args.append("-D")
    args.append('CURVED_LARGE="%s"' % large)
    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)

def run_openscad_hex(filename, scad, size, magnet_priority, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("size=%s" % size)
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    _magnet_setting(args, magnet_setting, magnet_priority)

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])

    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])

    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)

def run_openscad_hex_corner(filename, scad, angle, magnet_priority, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("ANGLE=%s" % angle)
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    _magnet_setting(args, magnet_setting, magnet_priority)

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])

    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])

    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)

def run_openscad_curved_inverted(filename, scad, x, cut, id, magnet_priority, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("x=%s" % x)
    args.append("-D")
    args.append("cut=%s" % cut)
    args.append("-D")
    args.append("id_radial_connectors=%s" % id)
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    _magnet_setting(args, magnet_setting, magnet_priority)
    if 'dragonlock_long_side_bays' in kwargs:
        args.append("-D")
        args.append('DRAGONLOCK_LONG_SIDE_BAYS="%s"' % kwargs['dragonlock_long_side_bays'])

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])
    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])
    if 'large' in kwargs:
        args.append("-D")
        args.append('CURVED_LARGE="%s"' % kwargs['large'])

    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)

def run_openscad_curved_radial(filename, scad, x, cut, angle, id, od, magnet_priority, id_magnets=False, od_magnets=False, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("x=%s" % x)
    args.append("-D")
    args.append("cut=%s" % cut)
    args.append("-D")
    args.append("angle=%s" % angle)
    args.append("-D")
    args.append("id_radial_connectors=%s" % id)
    args.append("-D")
    args.append("ID_MAGNETS=\"%s\"" % str(id_magnets).lower())
    args.append("-D")
    args.append("od_radial_connectors=%s" % od)
    args.append("-D")
    args.append("OD_MAGNETS=\"%s\"" % str(od_magnets).lower())
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    _magnet_setting(args, magnet_setting, magnet_priority)

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])

    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])

    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)


def run_openscad(filename, scad, x, y, magnet_priority, connector_setting=None, magnet_setting=None, **kwargs):
    args = []
    args.append("-o")
    args.append(filename)
    args.append("-D")
    args.append("x=%s" % x)
    args.append("-D")
    args.append("y=%s" % y)
    args.append("-D")
    args.append('SQUARE_BASIS="inch"')

    _connector_setting(args, connector_setting)
    # Shipped lock-only files with no 1-wide side use PRIORITY="magnets" (bead m69).
    lock_priority = kwargs.get('lock_priority', "lock") if x > 1 and y > 1 else "lock"
    # Without long-side bays, PRIORITY=lock keeps the 1-long notch-side bays the shipped 3x3+notch has (bead 6ub).
    if kwargs.get('dragonlock_long_side_bays') == "false":
        lock_priority = "lock"
    _magnet_setting(args, magnet_setting, magnet_priority, lock_priority, kwargs.get('no_magnet_hole', 0))
    if 'dragonlock_long_side_bays' in kwargs:
        args.append("-D")
        args.append('DRAGONLOCK_LONG_SIDE_BAYS="%s"' % kwargs['dragonlock_long_side_bays'])

    if 'supports' in kwargs:
        args.append("-D")
        args.append('SUPPORTS="%s"' % kwargs['supports'])
    if 'topless' in kwargs:
        args.append("-D")
        args.append('TOPLESS="%s"' % kwargs['topless'])
    if 'notch' in kwargs:
        args.append("-D")
        args.append('NOTCH="%s"' % kwargs['notch'])
    if 'notch_x' in kwargs:
        args.append("-D")
        args.append('NOTCH_X=%s' % kwargs['notch_x'])
    if 'notch_y' in kwargs:
        args.append("-D")
        args.append('NOTCH_Y=%s' % kwargs['notch_y'])
    if 'curved_magnets' in kwargs:
        args.append("-D")
        args.append('CURVED_MAGNETS="%s"' % kwargs['curved_magnets'])
    if 'wall_locks' in kwargs:
        args.append("-D")
        args.append('WALL_LOCKS="%s"' % kwargs['wall_locks'])
    if 'center' in kwargs:
        args.append("-D")
        args.append('CENTER="%s"' % kwargs['center'])
    if 'electronics' in kwargs:
        args.append("-D")
        args.append('ELECTRONICS="%s"' % kwargs['electronics'])
    if 'half' in kwargs:
        args.append("-D")
        args.append('HALF="%s"' % kwargs['half'])

    args.append(scad)
    print(filename)
    print(args)
    sh.openscad(*args)

def hex_coords():
    return [2,3,4]

def hex_corner_coords():
    return [60,120,240,300]

def riser_coords(limited=False):
    xsizes = [1,2,3,4]
    ysizes = [1,2,3,4]
    zsizes = [1,2,3,4]
    retlist = []
    if limited:
        xy = [(1,1), (2,2), (3,3), (4,4), (2,4), (4,2)]
        for x,y in xy:
            for z in zsizes:
                retlist.append((x,y,z))
    else:
        for x in xsizes:
            for y in ysizes:
                for z in zsizes:
                    retlist.append((x,y,z))
    return retlist

def coords(limited=False):
    if limited:
        return [(1,1), (2,2), (3,3), (4,4), (2,4), (4,2)]
    xsizes = [1,2,3,4]
    ysizes = [1,2,3,4]
    retlist = []
    for x in xsizes:
        for y in ysizes:
            retlist.append((x,y))
    return retlist

def minimal_coords(ones=True):
    if ones:
        return [(1,1), (2,1), (2,2), (3,1), (3,3), (4,1), (4,2), (4,4)]
    return [(2,2), (3,3), (4,2), (4,4)]

def corner_coords(ones=True):
    if ones:
        return [(1,1), (2,2), (3,3), (4,4)]
    return [(2,2), (3,3), (4,4)]

def connections(magnet_supports="true"):
    # magnet_supports: shipped hex corner and internal corner openlock,magnetic+flex use SUPPORTS=false, the rest true (bead m69).
    return [
        # dirname, active, connectors, connector_setting, magnet_setting, options, kv 
        ("magnetic+flex", True, ["magnetic"], None, "flex_magnetic", {"magnetic": "flex"}, {}),
        ("openlock", True, ["openlock"], "openlock", None, None, {"topless": "false"}),
        ("openlock+unsupported", True, ["openlock"], "openlock", None, {"openlock": "unsupported"}, {"supports": "false", "topless": "false"}),
        #("openlock+topless", True, ["openlock"], "openlock", None, {"openlock": "topless"}, {"topless": "true"}),
        ("openlock,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"magnetic": "flex"}, {"supports": magnet_supports, "topless": "false"}),
        ("openlock+unsupported,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "unsupported", "magnetic": "flex"}, {"supports": "false", "topless": "false"}),
        ("openlock+topless,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "topless", "magnetic": "flex"}, {"supports": "false", "topless": "true"}),
        #("infinitylock", True, ["infinitylock"], "infinitylock", None, None, {}),
        #("infinitylock,magnetic+flex", True, ["infinitylock", "magnetic"], "infinitylock", "flex_magnetic", {"magnetic": "flex"}, {}),
        ("dragonlock", True, ["dragonlock"], "dragonlock", None, None, {"lock_priority": "magnets", "supports": "false", "topless": "true"}),
        ("dragonlock,magnetic+flex", True, ["dragonlock", "magnetic"], "dragonlock", "flex_magnetic", {"magnetic": "flex"}, {"supports": "false", "topless": "true"}),
    ]

def curved_connections(magnet_supports="false"):
    # magnet_supports: shipped curved,inverted openlock,magnetic+flex uses SUPPORTS=true, the other curved shapes false (bead 6ub).
    # Topless is LOCK=openlock + TOPLESS=true: that is what the shipped curved topless files match (bead 0h3).
    return [
        # dirname, active, connectors, connector_setting, magnet_setting, options, kv 
        ("magnetic+flex", True, ["magnetic"], None, "flex_magnetic", {"magnetic": "flex"}, {}),
        ("openlock", True, ["openlock"], "openlock", None, None, {"topless": "false"}),
        ("openlock+unsupported", True, ["openlock"], "triplex", None, {"openlock": "unsupported"}, {"supports": "false", "topless": "false"}),
        #("openlock+topless", True, ["openlock"], "openlock", None, {"openlock": "topless"}, {"topless": "true"}),
        ("openlock,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"magnetic": "flex"}, {"supports": magnet_supports, "topless": "false"}),
        ("openlock+unsupported,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "unsupported", "magnetic": "flex"}, {"supports": "false", "topless": "false"}),
        ("openlock+topless,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "topless", "magnetic": "flex"}, {"supports": "false", "topless": "true"}),
        #("infinitylock", True, ["infinitylock"], "infinitylock", None, None, {}),
        #("infinitylock,magnetic+flex", True, ["infinitylock", "magnetic"], "infinitylock", "flex_magnetic", {"magnetic": "flex"}, {}),
        ("dragonlock", True, ["dragonlock"], "dragonlock", None, None, {"supports": "false", "topless": "true"}),
        ("dragonlock,magnetic+flex", True, ["dragonlock", "magnetic"], "dragonlock", "flex_magnetic", {"magnetic": "flex"}, {"supports": "false", "topless": "true"}),
    ]

def wall_lock_connections():
    return [
        # dirname, active, connectors, connector_setting, magnet_setting, options, kv 
        ("openlock,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"magnetic": "flex"}, {"topless": "false"}),
        ("openlock+unsupported,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "unsupported", "magnetic": "flex"}, {"supports": "false", "topless": "false"}),
        ("openlock+topless,magnetic+flex", True, ["openlock", "magnetic"], "openlock", "flex_magnetic", {"openlock": "topless", "magnetic": "flex"}, {"supports": "false", "topless": "true"}),
        #("infinitylock,magnetic+flex", True, ["infinitylock", "magnetic"], "infinitylock", "flex_magnetic", {"magnetic": "flex"}, {}),
        ("dragonlock,magnetic+flex", True, ["dragonlock", "magnetic"], "dragonlock", "flex_magnetic", {"magnetic": "flex"}, {"supports": "false", "topless": "true"}),
    ]

def snap_connections():
    # openlock-only snap twins. Topless is LOCK=openlock + TOPLESS=true: that is what the shipped flex and snap files match.
    return [
        # dirname, active, connectors, connector_setting, magnet_setting, options, kv
        ("magnetic+snap", True, ["magnetic"], None, "snap_magnetic", {"magnetic": "snap"}, {}),
        ("openlock,magnetic+snap", True, ["openlock", "magnetic"], "openlock", "snap_magnetic", {"magnetic": "snap"}, {"topless": "false"}),
        ("openlock+topless,magnetic+snap", True, ["openlock", "magnetic"], "openlock", "snap_magnetic", {"openlock": "topless", "magnetic": "snap"}, {"topless": "true"}),
    ]

def riser_connections():
    return [
        # dirname, active, connector, title, kv
        ("openlock", True, "openlock", "openlock", {}),
        #("infinitylock", True, "infinitylock", "infinitylock", {}),
        ("dragonlock", True, "dragonlocktriplex", "dragonlock", {}),
    ]

def riser_names(z):
    if z == 1:
        return "platform"
    elif z == 2:
        return "low"
    elif z == 3:
        return "medium"
    elif z == 4:
        return "high"
    assert False, "z can only be 1-4"

def riser_generate(coords, connections, shape, fxn, scad, **call_kwargs):
    def _run(fn, **kwargs):
        kwargs['x'] = x
        kwargs['y'] = y
        kwargs['z'] = z
        kwargs['lock'] = connector
        filename = fn + ".%s" % title
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)

    for connection in connections:
        dirname, active, connector, title, kv = connection
        kwargs = {**call_kwargs, **kv}  # fresh per row, so one row's kv never reaches the next
        for x, y, z in coords:
            shapename = shape
            size = "%sx%s" % (x,y)
            if 'large' in kwargs:
                size += ",%s" % kwargs['large']
            if 'notch' in kwargs:
                size += "+notch"
            shapename += ",%s" % riser_names(z)
            if active:
                print("%s/plain#riser+%s.%s.%s" % (dirname, shapename, size, title))
                path = make_folder("plain", "%s+riser" % shape, dirname)
                fn = "plain#riser+%s.%s" % (shapename, size)
                _run(fn, **kwargs)

def set_options(connectors, options):
    parts = []
    for connector in connectors:
        c = []
        c.append(connector)
        if options and connector in options:
            c.append("+")
            c.append(options[connector])
        parts.append("".join(c))
    return ",".join(parts)

def generate(coords, connections, shape, fxn, scad, flip=False, **call_kwargs):
    def _run(fn, connectors, magnet_priority, **kwargs):
        kwargs['x'] = x
        kwargs['y'] = y
        kwargs['connector_setting'] = connector_setting
        kwargs['magnet_setting'] = magnet_setting
        kwargs['magnet_priority'] = magnet_priority
        filename = fn + ".%s" % set_options(connectors, options)
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)
    

    for connection in connections:
        dirname, active, connectors, connector_setting, magnet_setting, options, kv = connection
        kwargs = {**call_kwargs, **kv}
        for x, y in coords:
            shapename = shape
            size = "%sx%s" % (x,y)
            if 'large' in kwargs:
                size += "+%s" % kwargs['large']
            if 'notch' in kwargs:
                size += "+notch"
            if kwargs.get('wall_locks') == "true":
                shapename += ",wall_locks"
            if kwargs.get('electronics') == "true":
                shapename = "electronics+" + shapename
            print("%s/plain#base+%s.%s.%s" % (dirname, shapename, size, set_options(connectors, options)))
            if active:
                path = make_folder("plain", shape, dirname)
                fn = "plain#base+%s.%s" % (shapename, size)
                if len(connectors) > 1:
                    if x == 1 or y == 1 or flip:
                        _run(fn, connectors, "lock", **kwargs)
                        _run(fn, connectors[::-1], "magnets", **kwargs)
                    else:
                        _run(fn, connectors, "magnets", **kwargs)
                else:
                    _run(fn, connectors, "magnets", **kwargs)

def curved_radial_generate(coords, connections, shape, fxn, scad, **call_kwargs):
    def _run(fn, connectors, magnet_priority, **kwargs):
        kwargs['x'] = x
        kwargs['cut'] = cut
        kwargs['angle'] = angle
        kwargs['id'] = id
        kwargs['id_magnets'] = id_magnets
        kwargs['od'] = od
        kwargs['od_magnets'] = od_magnets
        kwargs['connector_setting'] = connector_setting
        kwargs['magnet_setting'] = magnet_setting
        kwargs['magnet_priority'] = magnet_priority
        filename = fn + ".%s" % set_options(connectors, options)
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)

    for connection in connections:
        dirname, active, connectors, connector_setting, magnet_setting, options, kv = connection
        kwargs = {**call_kwargs, **kv}
        for x, cut, angle, id, od, id_magnets, od_magnets in coords:
            shapename = shape
            size = "%sr%s°" % (x,angle)
            print("%s/plain#base+%s.%s.%s" % (dirname, shapename, size, set_options(connectors, options)))
            if active:
                path = make_folder("plain", shape, dirname)
                fn = "plain#base+%s.%s" % (shapename, size)
                _run(fn, connectors, "magnets", **kwargs)

def magnet_only_priority(connectors):
    # Shipped magnet-only hex corner and curved inverted files use PRIORITY="magnets" (match-shipped audit G5).
    return "magnets" if connectors == ["magnetic"] else "lock"

def curved_inverted_generate(coords, connections, shape, fxn, scad, large=False, **call_kwargs):
    def _run(fn, connectors, magnet_priority, **kwargs):
        kwargs['x'] = x
        kwargs['cut'] = cut
        kwargs['id'] = id
        kwargs['connector_setting'] = connector_setting
        kwargs['magnet_setting'] = magnet_setting
        kwargs['magnet_priority'] = magnet_priority
        filename = fn + ".%s" % set_options(connectors, options)
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)

    for connection in connections:
        dirname, active, connectors, connector_setting, magnet_setting, options, kv = connection
        kwargs = {**call_kwargs, **kv}
        for x, cut, id, in coords:
            shapename = shape
            size = "%sx%s+%sr" % (x,x,cut)
            print("%s/plain#base+%s.%s.%s" % (dirname, shapename, size, set_options(connectors, options)))
            if active:
                path = make_folder("plain", shape, dirname)
                if large:
                    for l in ["a", "b", "c"]:
                        fn = "plain#base+%s,%s.%s" % (shapename, l, size)
                        kwargs['large'] = l
                        if l == "b" and len(connectors) > 1:
                            # Shipped b lock+magnet parts are magnet-first with PRIORITY="magnets" (snap b twins; bead adf).
                            _run(fn, connectors[::-1], "magnets", **kwargs)
                        else:
                            _run(fn, connectors, magnet_only_priority(connectors), **kwargs)
                else:
                    fn = "plain#base+%s.%s" % (shapename, size)
                    _run(fn, connectors, magnet_only_priority(connectors), **kwargs)

def hex_generate(sizes, connections, shape, fxn, scad, **call_kwargs):
    def _run(fn, connectors, magnet_priority, **kwargs):
        kwargs['size'] = size
        kwargs['connector_setting'] = connector_setting
        kwargs['magnet_setting'] = magnet_setting
        kwargs['magnet_priority'] = magnet_priority
        filename = fn + ".%s" % set_options(connectors, options)
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)
    
    for connection in connections:
        dirname, active, connectors, connector_setting, magnet_setting, options, kv = connection
        kwargs = {**call_kwargs, **kv}
        for size in sizes:
            if shape == 'hex':
                shapename = "60°"
            else:
                shapename = shape
            print("%s/plain#base+%s.%sx.%s" % (dirname, shapename, size, set_options(connectors, options)))
            if active:
                path = make_folder("plain", shapename, dirname)
                fn = "plain#base+%s.%sx" % (shapename, size)
                if len(connectors) > 1:
                    _run(fn, connectors, "magnets", **kwargs)
                else:
                    _run(fn, connectors, "magnets", **kwargs)

def hex_corner_generate(angles, connections, shape, fxn, scad, **call_kwargs):
    def _run(fn, connectors, magnet_priority, **kwargs):
        kwargs['angle'] = angle
        kwargs['connector_setting'] = connector_setting
        kwargs['magnet_setting'] = magnet_setting
        kwargs['magnet_priority'] = magnet_priority
        filename = fn + ".%s" % set_options(connectors, options)
        filename += ".stl"
        filename = "/".join([path, filename])
        fxn(filename, scad, **kwargs)
    
    for connection in connections:
        dirname, active, connectors, connector_setting, magnet_setting, options, kv = connection
        kwargs = {**call_kwargs, **kv}
        for angle in angles:
            if shape == 'hex_corner':
                shapename = "hex+corner"
            else:
                shapename = shape
            print("%s/plain#base+%s.%s°.%s" % (dirname, shapename, angle, set_options(connectors, options)))
            if active:
                path = make_folder("plain", shapename, dirname)
                fn = "plain#base+%s.%s°" % (shapename, angle)
                _run(fn, connectors, magnet_only_priority(connectors), **kwargs)
                if len(connectors) > 1:
                    _run(fn, connectors[::-1], "magnets", **kwargs)

def generate_curved_std():
    generate([(2,2)], curved_connections(), "curved", run_openscad, "bases-curved.scad")
    generate([(4,4)], curved_connections(), "curved", run_openscad, "bases-curved.scad", curved_magnets="true")
    generate([(4,4)], curved_connections(), "curved", run_openscad, "bases-curved.scad", curved_magnets="true", notch="true", notch_x=2, notch_y=2)
    generate([(6,6)], curved_connections(), "curved", run_openscad, "bases-curved.scad", curved_magnets="true")
    generate([(6,6)], curved_connections(), "curved", run_openscad, "bases-curved.scad", curved_magnets="true", notch="true", notch_x=3, notch_y=3)

def generate_curved_large():
    generate([(6,6)], curved_connections(), "curved", run_openscad_large_curved, "bases-curved.scad", flip=True, large="a")
    generate([(8,8)], curved_connections(), "curved", run_openscad_large_curved, "bases-curved.scad", large="a")
    generate([(6,6), (8,8)], curved_connections(), "curved", run_openscad_large_curved, "bases-curved.scad", large="b")
    generate([(6,6)], curved_connections(), "curved", run_openscad_large_curved, "bases-curved.scad", flip=True, large="c")
    generate([(8,8)], curved_connections(), "curved", run_openscad_large_curved, "bases-curved.scad", large="c")

def generate_curved_radial():
    curved_radial_generate([(2,0,90,0,3,False,False), (4,0,90,0,3,False,True)], curved_connections(), "curved+radial", run_openscad_curved_radial, "bases-curved-radial.scad")
    curved_radial_generate([(4,2,90,3,3,False,True), (4,2,45,1,1,False,True), (4,2,22.5,0,0,False,True)], curved_connections(), "curved+radial", run_openscad_curved_radial, "bases-curved-radial.scad")
    curved_radial_generate([(6,4,90,3,7,True,True), (6,4,45,3,3,True,True), (6,4,22.5,1,1,True,True), (6,4,11.25,0,0,True,True)], curved_connections(), "curved+radial", run_openscad_curved_radial, "bases-curved-radial.scad")

def generate_curved_inverted():
    # Shipped curved,inverted and square dragonlock have no center bays on sides longer than one square (bead 6ub).
    curved_inverted_generate([(3,2,3), (5,4,3)], curved_connections(magnet_supports="true"), "curved,inverted", run_openscad_curved_inverted, "bases-curved-inverted.scad", dragonlock_long_side_bays="false")
    curved_inverted_generate([(7,6,3)], curved_connections(magnet_supports="true"), "curved,inverted", run_openscad_curved_inverted, "bases-curved-inverted.scad", large=True, dragonlock_long_side_bays="false")

def generate_squares():
    generate(coords(), connections(), "square", run_openscad, "bases-square.scad", dragonlock_long_side_bays="false")
    generate([(3,3)], connections(), "square", run_openscad, "bases-square.scad", flip=True, notch="true", notch_x=2, notch_y=2, dragonlock_long_side_bays="false")
    # The shipped 4x4+notch openlock (2023) alone was rendered with MAGNET_HOLE=6 without magnets; openlock's edge_width follows it (bead 6ub).
    generate([(4,4)], [c for c in connections() if c[0] != "openlock"], "square", run_openscad, "bases-square.scad", flip=True, notch="true", notch_x=2, notch_y=2, dragonlock_long_side_bays="false")
    generate([(4,4)], [c for c in connections() if c[0] == "openlock"], "square", run_openscad, "bases-square.scad", flip=True, notch="true", notch_x=2, notch_y=2, dragonlock_long_side_bays="false", no_magnet_hole=6)
    generate([(6,4),(6,6),(8,8)], connections(), "square,grid", run_openscad, "bases-square.scad", center="grid", dragonlock_long_side_bays="false")

def generate_square_s2w_wall():
    generate(minimal_coords(ones=False), wall_lock_connections(), "square+s2w+wall", run_openscad, "bases-square-wall.scad", wall_locks="true")
    # bases-square-wall.scad defaults WALL_LOCKS to true; the shipped plain s2w walls are false (bead m69).
    generate(minimal_coords(ones=False), connections(), "square+s2w+wall", run_openscad, "bases-square-wall.scad", wall_locks="false")

def generate_square_s2w_corner():
    generate(minimal_coords(ones=False), wall_lock_connections(), "square+s2w+corner", run_openscad, "bases-square-corner.scad", wall_locks="true")
    generate(minimal_coords(ones=False), connections(), "square+s2w+corner", run_openscad, "bases-square-corner.scad")

def generate_square_s2w_internal_corner():
    generate([(2,2)], connections(magnet_supports="false"), "square+s2w+internal_corner", run_openscad, "bases-square-internal_corner.scad")

def generate_hallway_snap():
    generate([(2,2)], snap_connections(), "hallway", run_openscad, "bases-hallway.scad", electronics="false")
    generate([(2,2)], snap_connections(), "hallway", run_openscad, "bases-hallway.scad", electronics="true")

def generate_phone_portal_snap():
    # Portal names put magnets first, and the halves keep the whole portal's 8x2 size but render at x=4.
    for dirname, active, connectors, connector_setting, magnet_setting, options, kv in snap_connections():
        path = make_folder("plain", "phone_portal", dirname)
        for half, x in (("none", 8), ("left", 4), ("right", 4)):
            shapename = "phone_portal" if half == "none" else "phone_portal+" + half
            filename = "%s/plain#base+%s.8x2.%s.stl" % (path, shapename, set_options(connectors[::-1], options))
            run_openscad(filename, "bases-portal.scad", x, 2, "magnets", connector_setting, magnet_setting, half=half, **kv)

def generate_curved_radial_snap():
    # Only the 4r90 twin is missing; the flex 4r90 file is the (4,2,90,3,3) row, which overwrites (4,0,90,0,3) in generate_curved_radial.
    topless = [c for c in snap_connections() if c[0] == "openlock+topless,magnetic+snap"]
    curved_radial_generate([(4,2,90,3,3,False,True)], topless, "curved+radial", run_openscad_curved_radial, "bases-curved-radial.scad")

def generate_angled():
    generate(coords(True), connections(), "angled", run_openscad, "bases-diagonal.scad")

def generate_hexes():
    #hex_generate(hex_coords(), connections(), "hex", run_openscad_hex, "bases-hex.scad")
    hex_corner_generate(hex_corner_coords(), connections(magnet_supports="false"), "hex+corner", run_openscad_hex_corner, "bases-hex-corner.scad")

def generate_square_risers():
    riser_generate(riser_coords(), riser_connections(), "square", run_openscad_risers, "risers_square.scad")

def generate_curved_risers():
    riser_generate(riser_coords(True), riser_connections(), "curved", run_openscad_risers, "risers_curved.scad")

def run_openscad_single_piece(filename, scad, x, y, connection):
    args = ["-o", filename, "-D", "x=%s" % x, "-D", "y=%s" % y, "-D", 'CONNECTION="%s"' % connection, scad]
    print(filename)
    print(args)
    sh.openscad(*args)

def generate_single_piece(fxn=run_openscad_single_piece):
    # Bases fused under a wall-on-tile floor for one-piece prints: openlock, dragonlock, magnetic+snap and the two clip+snap pairs, in the guide's eight sizes.
    for connection in ["openlock", "dragonlock", "magnetic+snap", "openlock,magnetic+snap", "dragonlock,magnetic+snap"]:
        path = make_folder("plain", "square+single_piece", connection)
        for x, y in minimal_coords():
            if (x, y) == (1, 1) and "," in connection:
                continue # one bay per side, so no room for both
            fxn("%s/plain#base+single_piece+square,hidden.%sx%s.%s.stl" % (path, x, y, connection), "bases-single_piece.scad", x, y, connection)

def generate_bases(options, args):
    def _runme(names, fxn):
        if len(args) == 0:
            return fxn()
        for name in names:
            if name in args:
                return fxn()

    #_runme(["squares"], generate_squares)
    #_runme(["square_s2w", "square_s2w.wall"], generate_square_s2w_wall)
    #_runme(["square_s2w", "square_s2w.corner"], generate_square_s2w_corner)
    #_runme(["square_s2w", "square_s2w.internal_corner"], generate_square_s2w_internal_corner)
    #_runme(["hexes"], generate_hexes)
    #_runme(["angled"], generate_angled)
    #_runme(["curved", "curved.std"], generate_curved_std)
    #_runme(["curved", "curved.large"], generate_curved_large)
    #_runme(["curved", "curved.radial"], generate_curved_radial)
    #_runme(["curved", "curved.inverted"], generate_curved_inverted)
    #_runme(["risers", "risers.square"], generate_square_risers)
    #_runme(["risers", "risers.curved"], generate_curved_risers)
    #_runme(["snap_twins", "hallway"], generate_hallway_snap)
    #_runme(["snap_twins", "phone_portal"], generate_phone_portal_snap)
    #_runme(["snap_twins", "curved.radial"], generate_curved_radial_snap)
    #_runme(["single_piece"], generate_single_piece)

def option_parser(usage):
	parser = OptionParser(usage=usage)
	return parser

def validate_args(args):
    shapes = [
        "squares",
        "square_s2w",
        "square_s2w.wall",
        "square_s2w.corner",
        "hexes",
        "angled",
        "curved",
        "curved.std",
        "curved.large",
        "curved.std",
        "curved.radial",
        "curved.inverted",
        "risers"
        "risers.square",
        "risers.curved",
        "snap_twins",
        "hallway",
        "phone_portal",
        "single_piece",
    ]
    for arg in args:
        if arg not in shapes:
            print("Invalid shape: %s" % arg)
            sys.exit(1)

def main():
    usage = "usage: %prog [options] [filenames]\nGenerates bases"
    parser = OptionParser(usage=usage)
    (options, args) = parser.parse_args()
    validate_args(args)
    generate_bases(options, args)

if __name__ == "__main__":
	sys.exit(main())
