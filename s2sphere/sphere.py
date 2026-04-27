from __future__ import print_function, unicode_literals, division

from future.builtins import int
from future.builtins import range

import bisect
import decimal
import functools
import heapq
import math


@functools.total_ordering
class Angle(object):
    """A one-dimensional angle (as opposed to a two-dimensional solid angle).

    It has methods for converting angles to or from radians and degrees.

    :param float radians:
        angle in radians

    see :cpp:class:`S1Angle`
    """

    def __init__(self, radians=0):
        if not isinstance(radians, (float, int)):
            raise ValueError()
        self.__radians = radians

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                self.__radians == other.__radians)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        return self.__radians < other.__radians

    def __add__(self, other):
        return self.__class__.from_radians(self.__radians + other.__radians)

    def __repr__(self):
        return '{}: {}'.format(self.__class__.__name__, self.__radians)

    @classmethod
    def from_degrees(cls, degrees):
        """class generator

        :param float degrees:
            degrees

        """
        pass

    @classmethod
    def from_radians(cls, radians):
        return cls(radians)

    @property
    def radians(self):
        pass

    @property
    def degrees(self):
        pass


class Point(object):
    """A point in 3d Euclidean space.

    "Normalized" points are points on the unit sphere.

    see :cpp:type:`S2Point`
    """

    def __init__(self, x, y, z):
        self.__point = (x, y, z)

    def __getitem__(self, index):
        return self.__point[index]

    def __neg__(self):
        return self.__class__(-self[0], -self[1], -self[2])

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                self.__point == other.__point)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.__point)

    def __repr__(self):
        return 'Point: {}'.format(self.__point)

    def __add__(self, other):
        return self.__class__(self[0] + other[0],
                              self[1] + other[1],
                              self[2] + other[2])

    def __sub__(self, other):
        return self.__class__(self[0] - other[0],
                              self[1] - other[1],
                              self[2] - other[2])

    def __mul__(self, other):
        return self.__class__(self[0] * other,
                              self[1] * other,
                              self[2] * other)

    def __rmul__(self, other):
        return self.__class__(self[0] * other,
                              self[1] * other,
                              self[2] * other)

    def abs(self):
        return self.__class__(math.fabs(self.__point[0]),
                              math.fabs(self.__point[1]),
                              math.fabs(self.__point[2]))

    def largest_abs_component(self):
        pass

    def angle(self, other):
        pass

    def cross_prod(self, other):
        pass

    def dot_prod(self, other):
        pass

    def norm2(self):
        x, y, z = self.__point
        return x * x + y * y + z * z

    def norm(self):
        return math.sqrt(self.norm2())

    def normalize(self):
        pass


class LatLng(object):
    """A point on a sphere in latitute-longitude coordinates.

    see :cpp:class:`S2LatLng`
    """

    @classmethod
    def from_degrees(cls, lat, lng):
        pass

    @classmethod
    def from_radians(cls, lat, lng):
        return cls(lat, lng)

    @classmethod
    def from_point(cls, point):
        pass

    @classmethod
    def from_angles(cls, lat, lng):
        return cls(lat.radians, lng.radians)

    @classmethod
    def default(cls):
        pass

    @classmethod
    def invalid(cls):
        pass

    def __init__(self, lat, lng):
        self.__coords = (lat, lng)

    def __eq__(self, other):
        return isinstance(other, LatLng) and self.__coords == other.__coords

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.__coords)

    def __repr__(self):
        return 'LatLng: {},{}'.format(math.degrees(self.__coords[0]),
                                      math.degrees(self.__coords[1]))

    def __add__(self, other):
        return self.__class__(self.lat().radians + other.lat().radians,
                              self.lng().radians + other.lng().radians)

    def __sub__(self, other):
        return self.__class__(self.lat().radians - other.lat().radians,
                              self.lng().radians - other.lng().radians)

    # only implemented so we can do scalar * LatLng
    def __rmul__(self, other):
        return self.__class__(other * self.lat().radians,
                              other * self.lng().radians)

    @staticmethod
    def latitude(point):
        pass

    @staticmethod
    def longitude(point):
        pass

    def lat(self):
        return Angle.from_radians(self.__coords[0])

    def lng(self):
        return Angle.from_radians(self.__coords[1])

    def is_valid(self):
        return (abs(self.lat().radians) <= (math.pi / 2) and
                abs(self.lng().radians) <= math.pi)

    def to_point(self):
        pass

    def normalized(self):
        pass

    def approx_equals(self, other, max_error=1e-15):
        pass

    def get_distance(self, other):
        pass


class Cap(object):
    """A spherical cap, which is a portion of a sphere cut off by a plane.

    see :cpp:class:`S2Cap`
    """

    ROUND_UP = 1.0 + 1.0 / (1 << 52)

    def __init__(self, axis=Point(1, 0, 0), height=-1):
        self.__axis = axis
        self.__height = height

    def __repr__(self):
        return '{}: {} {}'.format(self.__class__.__name__, self.__axis,
                                  self.__height)

    @classmethod
    def from_axis_height(cls, axis, height):
        pass

    @classmethod
    def from_axis_angle(cls, axis, angle):
        pass

    @classmethod
    def get_height_for_angle(cls, radians):
        pass

    @classmethod
    def from_axis_area(cls, axis, area):
        pass

    @classmethod
    def empty(cls):
        pass

    @classmethod
    def full(cls):
        pass

    def height(self):
        return self.__height

    def axis(self):
        return self.__axis

    def area(self):
        """2 * pi * height"""
        pass

    def angle(self):
        pass

    def is_valid(self):
        return is_unit_length(self.axis()) and self.height() <= 2

    def is_empty(self):
        return self.height() < 0

    def is_full(self):
        pass

    def get_cap_bound(self):
        pass

    def add_point(self, point):
        pass

    def complement(self):
        pass

    def contains(self, other):
        pass

    def interior_contains(self, other):
        pass

    def intersects(self, *args):
        pass

    def may_intersect(self, other):
        pass

    def interior_intersects(self, other):
        pass

    def get_rect_bound(self):
        pass

    def approx_equals(self, other, max_error=1e-14):
        pass

    def expanded(self, distance):
        pass


class LatLngRect(object):
    """A rectangle in latitude-longitude space.

    see :cpp:class:`S2LatLngRect`
    """

    def __init__(self, *args):
        if len(args) == 0:
            self.__lat = LineInterval.empty()
            self.__lng = SphereInterval.empty()
        elif isinstance(args[0], LatLng) and isinstance(args[1], LatLng):
            lo, hi = args
            self.__lat = LineInterval(lo.lat().radians, hi.lat().radians)
            self.__lng = SphereInterval(lo.lng().radians, hi.lng().radians)
        elif isinstance(args[0], LineInterval) \
                and isinstance(args[1], SphereInterval):
            self.__lat, self.__lng = args
        else:
            raise NotImplementedError()

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                self.lat() == other.lat() and self.lng() == other.lng())

    def __ne__(self, other):
        return not self.__eq__(other)

    def __repr__(self):
        return '{}: {}, {}'.format(self.__class__.__name__,
                                   self.lat(), self.lng())

    def lat(self):
        return self.__lat

    def lng(self):
        return self.__lng

    def lat_lo(self):
        return Angle.from_radians(self.lat().lo())

    def lat_hi(self):
        return Angle.from_radians(self.lat().hi())

    def lng_lo(self):
        return Angle.from_radians(self.lng().lo())

    def lng_hi(self):
        return Angle.from_radians(self.lng().hi())

    def lo(self):
        return LatLng.from_angles(self.lat_lo(), self.lng_lo())

    def hi(self):
        return LatLng.from_angles(self.lat_hi(), self.lng_hi())

    # Construct a rectangle of the given size centered around the given point.
    # "center" needs to be normalized, but "size" does not.  The latitude
    # interval of the result is clamped to [-90,90] degrees, and the longitude
    # interval of the result is Full() if and only if the longitude size is
    # 360 degrees or more.  Examples of clamping (in degrees):
    #
    #   center=(80,170),  size=(40,60)   -> lat=[60,90],   lng=[140,-160]
    #   center=(10,40),   size=(210,400) -> lat=[-90,90],  lng=[-180,180]
    #   center=(-90,180), size=(20,50)   -> lat=[-90,-80], lng=[155,-155]
    @classmethod
    def from_center_size(cls, center, size):
        pass

    @classmethod
    def from_point(cls, p):
        pass

    @classmethod
    def from_point_pair(cls, a, b):
        pass

    @classmethod
    def full_lat(cls):
        pass

    @classmethod
    def full_lng(cls):
        pass

    @classmethod
    def full(cls):
        pass

    def is_full(self):
        pass

    def is_valid(self):
        return (math.fabs(self.lat().lo()) <= math.pi / 2.0 and
                math.fabs(self.lat().hi()) <= math.pi / 2.0 and
                self.lng().is_valid() and
                self.lat().is_empty() == self.lng().is_empty())

    @classmethod
    def empty(cls):
        pass

    def get_center(self):
        pass

    def get_size(self):
        pass

    def get_vertex(self, k):
        # Twiddle bits to return the points in CCW order (SW, SE, NE, NW)
        pass

    def area(self):
        """Area in steradians."""
        pass

    def is_empty(self):
        return self.lat().is_empty()

    def is_point(self):
        pass

    def convolve_with_cap(self, angle):
        pass

    def contains(self, other):
        pass

    def interior_contains(self, other):
        pass

    def may_intersect(self, cell):
        pass

    def intersects(self, *args):
        pass

    @classmethod
    def intersects_lng_edge(cls, a, b, lat, lng):
        pass

    @classmethod
    def intersects_lat_edge(cls, a, b, lat, lng):
        pass

    def interior_intersects(self, *args):
        pass

    def union(self, other):
        pass

    def intersection(self, other):
        pass

    # Return a rectangle that contains all points whose latitude distance from
    # this rectangle is at most margin.lat(), and whose longitude distance
    # from this rectangle is at most margin.lng().  In particular, latitudes
    # are clamped while longitudes are wrapped.  Note that any expansion of an
    # empty interval remains empty, and both components of the given margin
    # must be non-negative.  "margin" does not need to be normalized.
    #
    # NOTE: If you are trying to grow a rectangle by a certain *distance* on
    # the sphere (e.g. 5km), use the ConvolveWithCap() method instead.
    def expanded(self, margin):
        pass

    def approx_equals(self, other, max_error=1e-15):
        pass

    def get_cap_bound(self):
        pass


# Constants for CellId
LOOKUP_BITS = 4
SWAP_MASK = 0x01
INVERT_MASK = 0x02

POS_TO_IJ = ((0, 1, 3, 2),
             (0, 2, 3, 1),
             (3, 2, 0, 1),
             (3, 1, 0, 2))
POS_TO_ORIENTATION = [SWAP_MASK, 0, 0, INVERT_MASK | SWAP_MASK]
LOOKUP_POS = [None] * (1 << (2 * LOOKUP_BITS + 2))
LOOKUP_IJ = [None] * (1 << (2 * LOOKUP_BITS + 2))


def _init_lookup_cell(level, i, j, orig_orientation, pos, orientation):
    if level == LOOKUP_BITS:
        ij = (i << LOOKUP_BITS) + j
        LOOKUP_POS[(ij << 2) + orig_orientation] = (pos << 2) + orientation
        LOOKUP_IJ[(pos << 2) + orig_orientation] = (ij << 2) + orientation
    else:
        level = level + 1
        i <<= 1
        j <<= 1
        pos <<= 2
        r = POS_TO_IJ[orientation]
        for index in range(4):
            _init_lookup_cell(
                level, i + (r[index] >> 1),
                j + (r[index] & 1), orig_orientation,
                pos + index, orientation ^ POS_TO_ORIENTATION[index],
            )


_init_lookup_cell(0, 0, 0, 0, 0, 0)
_init_lookup_cell(0, 0, 0, SWAP_MASK, 0, SWAP_MASK)
_init_lookup_cell(0, 0, 0, INVERT_MASK, 0, INVERT_MASK)
_init_lookup_cell(0, 0, 0, SWAP_MASK | INVERT_MASK, 0, SWAP_MASK | INVERT_MASK)


@functools.total_ordering
class CellId(object):
    """S2 cell id

    The 64-bit ID has:

    - 3 bits to encode the face
    - 0-60 bits to encode the position
    - a 1

    The final 1 is the least significant bit (lsb) in the underlying integer
    representation and is returned with :func:`s2sphere.CellId.lsb`.

    see :cpp:class:`S2CellId`
    """

    # projection types
    LINEAR_PROJECTION = 0
    TAN_PROJECTION = 1
    QUADRATIC_PROJECTION = 2

    # current projection used
    PROJECTION = QUADRATIC_PROJECTION

    FACE_BITS = 3
    NUM_FACES = 6

    MAX_LEVEL = 30
    POS_BITS = 2 * MAX_LEVEL + 1
    MAX_SIZE = 1 << MAX_LEVEL

    WRAP_OFFSET = NUM_FACES << POS_BITS

    def __init__(self, id_=0):
        self.__id = id_ % 0xffffffffffffffff

    def __repr__(self):
        return 'CellId: {:016x}'.format(self.id())

    def __hash__(self):
        return hash(self.id())

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.id() == other.id()

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        return self.id() < other.id()

    @classmethod
    def from_lat_lng(cls, ll):
        pass

    @classmethod
    def from_point(cls, p):
        pass

    @classmethod
    def from_face_pos_level(cls, face, pos, level):
        return cls((face << cls.POS_BITS) + (pos | 1)).parent(level)

    @classmethod
    def from_face_ij(cls, face, i, j):
        pass

    @classmethod
    def from_face_ij_wrap(cls, face, i, j):
        # Convert i and j to the coordinates of a leaf cell just beyond the
        # boundary of this face.  This prevents 32-bit overflow in the case
        # of finding the neighbors of a face cell
        pass

    @classmethod
    def from_face_ij_same(cls, face, i, j, same_face):
        pass

    @classmethod
    def st_to_ij(cls, s):
        pass

    @classmethod
    def lsb_for_level(cls, level):
        return 1 << (2 * (cls.MAX_LEVEL - level))

    def parent(self, *args):
        assert self.is_valid()
        if len(args) == 0:
            assert not self.is_face()
            new_lsb = self.lsb() << 2
            return self.__class__((self.id() & -new_lsb) | new_lsb)
        elif len(args) == 1:
            level = args[0]
            assert level >= 0
            assert level <= self.level()
            new_lsb = self.__class__.lsb_for_level(level)
            return self.__class__((self.id() & -new_lsb) | new_lsb)

    def child(self, pos):
        pass

    def contains(self, other):
        pass

    def intersects(self, other):
        pass

    def is_face(self):
        return (self.id() & (self.lsb_for_level(0) - 1)) == 0

    def id(self):
        pass

    def is_valid(self):
        return ((self.face() < self.__class__.NUM_FACES) and
                (self.lsb() & 0x1555555555555555) != 0)

    def lsb(self):
        return self.id() & -self.id()

    def face(self):
        return self.id() >> self.__class__.POS_BITS

    def pos(self):
        # is this correct?
        pass

    def is_leaf(self):
        return (self.id() & 1) != 0

    def level(self):
        if self.is_leaf():
            return self.__class__.MAX_LEVEL

        x = (self.id() & 0xffffffff)
        level = -1
        if x != 0:
            level += 16
        else:
            # is this correct?
            x = ((self.id() >> 32) & 0xffffffff)

        x &= -x
        if x & 0x00005555:
            level += 8
        if x & 0x00550055:
            level += 4
        if x & 0x05050505:
            level += 2
        if x & 0x11111111:
            level += 1

        assert level >= 0
        assert level <= self.__class__.MAX_LEVEL
        return level

    def child_begin(self, *args):
        pass

    def child_end(self, *args):
        pass

    def prev(self):
        pass

    def next(self):
        pass

    def children(self, *args):
        pass

    def range_min(self):
        pass

    def range_max(self):
        pass

    @classmethod
    def begin(cls, level):
        pass

    @classmethod
    def end(cls, level):
        pass

    @classmethod
    def walk(cls, level):
        """Walk along a Hilbert curve at the given level.

        This function does not exist in the SWIG bindings of the original C++
        library. It provides a more Pythonic way to iterate over cells.

        :returns:
            Iterator over instances of :class:`CellId` s.
        """
        pass

    @classmethod
    def walk_fast(cls, level):
        """Walk along a Hilbert curve at the given level.

        This function does not exist in the SWIG bindings of the original C++
        library. It provides a more Pythonic way to iterate over cells.

        Use with caution: this repeatedly mutates a single instance with a
        changing ``id``. If you save the object, it will change out from
        underneath you.

        :returns:
            Iterator over ids in the same instance of :class:`CellId`.
        """
        pass

    @classmethod
    def none(cls):
        pass

    def prev_wrap(self):
        pass

    def next_wrap(self):
        pass

    def advance_wrap(self, steps):
        pass

    def advance(self, steps):
        pass

    # Return the S2LatLng corresponding to the center of the given cell.
    def to_lat_lng(self):
        pass

    def to_point_raw(self):
        pass

    def to_point(self):
        pass

    def get_center_si_ti(self):
        pass

    def get_center_uv(self):
        """center of the cell in (u, v) coordinates

        :rtype: pair
        """
        pass

    def to_face_ij_orientation(self):
        pass

    def get_edge_neighbors(self):
        pass

    def get_vertex_neighbors(self, level):
        """Return the neighbors of closest vertex to this cell.

        Normally there are four neighbors, but the closest vertex may only have
        three neighbors if it is one of the 8 cube vertices.
        """
        pass

    def get_all_neighbors(self, nbr_level):
        pass

    def get_size_ij(self, *args):
        pass

    def to_token(self):
        """A unique string token for this cell id.

        This is a hex encoded version of the cell id with the right zeros
        stripped of.
        """
        pass

    @classmethod
    def from_token(cls, token):
        """Creates a CellId from a hex encoded cell id string, called a token.

        :param str token:
            A hex representation of the cell id. If the input is shorter than
            16 characters, zeros are appended on the right.
        """
        pass

    @classmethod
    def st_to_uv(cls, s):
        pass

    @classmethod
    def uv_to_st(cls, u):
        pass

    @classmethod
    def max_edge(cls):
        pass

    @classmethod
    def max_angle_span(cls):
        pass

    @classmethod
    def max_diag(cls):
        pass

    @classmethod
    def min_width(cls):
        pass


class Metric(object):
    """Metric

    The classes :class:`s2sphere.LengthMetric` and
    :class:`s2sphere.AreaMetric` are specializations of this class.

    see :cpp:class:`S2::Metric`
    """

    def __init__(self, deriv, dim):
        self.__deriv = deriv
        self.__dim = dim

    def deriv(self):
        return self.__deriv

    def get_value(self, level):
        """The value of this metric at a given level.

        :returns:
            Depending on whether this is used in one or two dimensions, this is
            an angle in radians or a solid angle in steradians.
        """
        pass

    def get_closest_level(self, value):
        """Closest cell level according to the given value.

        Return the level at which the metric has approximately the given
        value.  For example, ``s2sphere.AVG_EDGE.get_closest_level(0.1)``
        returns the level at which the average cell edge length is
        approximately 0.1. The return value is always a valid level.

        :param value:
            Depending on whether this is used in one or two dimensions, this is
            an angle in radians or a solid angle in steradians.
        """
        pass

    def get_min_level(self, value):
        """Minimum cell level for given value.

        Return the minimum level such that the metric is at most the given
        value, or ``s2sphere.CellId.MAX_LEVEL`` if there is no such level.
        For example, ``s2sphere.MAX_DIAG.get_min_level(0.1)`` returns the
        minimum level such that all cell diagonal lengths are 0.1 or smaller.
        The return value is always a valid level.

        :param value:
            Depending on whether this is used in one or two dimensions, this is
            an angle in radians or a solid angle in steradians.
        """
        pass

    def get_max_level(self, value):
        """Maximum cell level for given value.

        Return the maximum level such that the metric is at least the given
        value, or zero if there is no such level.  For example,
        ``s2sphere.MIN_WIDTH.get_max_level(0.1)`` returns the maximum level
        such that all cells have a minimum width of 0.1 or larger.
        The return value is always a valid level.

        :param value:
            Depending on whether this is used in one or two dimensions, this is
            an angle in radians or a solid angle in steradians.
        """
        pass


class LengthMetric(Metric):
    """Length metric. A 1D specialization of :class:`s2sphere.Metric`.

    Preconfigured instances of this class are
    :const:`s2sphere.AVG_ANGLE_SPAN`,
    :const:`s2sphere.MIN_ANGLE_SPAN`,
    :const:`s2sphere.MAX_ANGLE_SPAN`,
    :const:`s2sphere.AVG_EDGE`,
    :const:`s2sphere.MIN_EDGE`,
    :const:`s2sphere.MAX_EDGE`,
    :const:`s2sphere.AVG_DIAG`,
    :const:`s2sphere.MIN_DIAG`,
    :const:`s2sphere.MAX_DIAG`,
    :const:`s2sphere.AVG_WIDTH`,
    :const:`s2sphere.MIN_WIDTH` and
    :const:`s2sphere.MAX_WIDTH`.

    see :cpp:class:`S2::LengthMetric`
    """
    def __init__(self, deriv):
        super(LengthMetric, self).__init__(deriv, 1)


AVG_ANGLE_SPAN = LengthMetric(math.pi / 2)  # true for all projections
MIN_ANGLE_SPAN = LengthMetric(4 / 3)  # quadratic projection
MAX_ANGLE_SPAN = LengthMetric(1.704897179199218452)  # quadratic projection

AVG_EDGE = LengthMetric(1.459213746386106062)  # quadratic projection
MIN_EDGE = LengthMetric(2 * math.sqrt(2) / 3)  # quadratic projection
MAX_EDGE = LengthMetric(MAX_ANGLE_SPAN.deriv())  # true for all projections

AVG_DIAG = LengthMetric(2.060422738998471683)  # quadratic projection
MIN_DIAG = LengthMetric(8 * math.sqrt(2) / 9)  # quadratic projection
MAX_DIAG = LengthMetric(2.438654594434021032)  # quadratic projection

AVG_WIDTH = LengthMetric(1.434523672886099389)  # quadratic projection
MIN_WIDTH = LengthMetric(2 * math.sqrt(2) / 3)  # quadratic projection
MAX_WIDTH = LengthMetric(MAX_ANGLE_SPAN.deriv())  # true for all projections


class AreaMetric(Metric):
    """Area metric. A 2D specialization of `s2sphere.Metric` (check for API).

    Preconfigured instances of this class are `s2sphere.AVG_AREA`,
    `s2sphere.MIN_AREA`, `s2sphere.MAX_AREA`.

    See C++ docs at :cpp:class:`S2::AreaMetric`.
    """
    def __init__(self, deriv):
        super(AreaMetric, self).__init__(deriv, 2)


#: Average cell area for all projections.
AVG_AREA = AreaMetric(4 * math.pi / 6)


#: Minimum cell area for quadratic projections.
MIN_AREA = AreaMetric(8 * math.sqrt(2) / 9)


#: Maximum cell area for quadratic projections.
MAX_AREA = AreaMetric(2.635799256963161491)


def drem(x, y):
    """Like fmod but rounds to nearest integer instead of floor."""
    pass


def valid_face_xyz_to_uv(face, p):
    pass


def xyz_to_face_uv(p):
    pass


def face_xyz_to_uv(face, p):
    """(face, XYZ) to UV

    see :cpp:func:`S2::FaceXYZtoUV`
    """
    pass


def face_uv_to_xyz(face, u, v):
    """(face, u, v) to xyz

    see :cpp:func:`S2::FaceUVtoXYZ`
    """
    pass


def get_norm(face):
    pass


def get_u_norm(face, u):
    """Vector normal to the positive v-axis and the plane through the origin.

    The vector is normal to the positive v-axis and a plane that contains the
    origin and the v-axis.

    The right-handed normal (not necessarily unit length) for an
    edge in the direction of the positive v-axis at the given u-value on
    the given face.  (This vector is perpendicular to the plane through
    the sphere origin that contains the given edge.)

    :rtype: Point

    see :cpp:func:`S2::GetUNorm`
    """
    pass


def get_v_norm(face, v):
    """Vector normal to the positive u-axis and the plane through the origin.

    The vector is normal to the positive u-axis and a plane that contains the
    origin and the u-axis.

    Return the right-handed normal (not necessarily unit length) for an
    edge in the direction of the positive u-axis at the given v-value on
    the given face.

    see :cpp:func:`S2::GetVNorm`
    """
    pass


def get_u_axis(face):
    pass


def get_v_axis(face):
    pass


def is_unit_length(p):
    return math.fabs(p.norm() * p.norm() - 1) <= 1e-15


def ortho(a):
    """see :cpp:func:`S2::Ortho`"""
    pass


def origin():
    """A unique and empirically chosen reference point.

    see :cpp:func:`S2::Origin`
    """
    pass


def robust_cross_prod(a, b):
    """A numerically more robust cross product.

    The direction of :math:`a \\times b` becomes unstable as :math:`(a + b)` or
    :math:`(a - b)` approaches zero.  This leads to situations where
    :math:`a \\times b` is not very orthogonal to :math:`a` and/or :math:`b`.
    We could fix this using Gram-Schmidt, but we also want
    :math:`b \\times a = - a \\times b`.

    The easiest fix is to just compute the cross product of :math:`(b+a)` and
    :math:`(b-a)`. Mathematically, this cross product is exactly twice the
    cross product of :math:`a` and :math:`b`, but it has the numerical
    advantage that :math:`(b+a)` and :math:`(b-a)` are always perpendicular
    (since :math:`a` and :math:`b` are unit length).  This
    yields a result that is nearly orthogonal to both :math:`a` and :math:`b`
    even if these two values differ only in the lowest bit of one component.

    see :cpp:func:`S2::RobustCrossProd`
    """
    pass


def simple_crossing(a, b, c, d):
    """see :cpp:func:`S2EdgeUtil::SimpleCrossing`"""
    pass


def girard_area(a, b, c):
    """see :cpp:func:`S2::GirardArea`"""
    pass


def area(a, b, c):
    """Area of the triangle (a, b, c).

    see :cpp:func:`S2::Area`
    """
    pass


def simple_ccw(a, b, c):
    """Simple Counterclockwise test.

    Return true if the points A, B, C are strictly counterclockwise.  Return
    false if the points are clockwise or collinear (i.e. if they are all
    contained on some great circle).

    Due to numerical errors, situations may arise that are mathematically
    impossible, e.g. ABC may be considered strictly CCW while BCA is not.
    However, the implementation guarantees the following:

      If simple_ccw(a,b,c), then !simple_ccw(c,b,a) for all a,b,c.

    see :cpp:func:`S2::SimpleCCW`
    """
    pass


class Interval(object):
    """Interval interface"""
    def __init__(self, lo, hi):
        # self.__bounds = [args[0], args[1]]
        self.__bounds = (lo, hi)

    def __repr__(self):
        return '{}: ({}, {})'.format(
            self.__class__.__name__, self.__bounds[0], self.__bounds[1])

    def lo(self):
        return self.__bounds[0]

    def hi(self):
        return self.__bounds[1]

    def bound(self, i):
        pass

    def bounds(self):
        pass

    @classmethod
    def empty(cls):
        pass


class LineInterval(Interval):
    """Line Interval in R1

    see :cpp:class:`R1Interval`
    """

    def __init__(self, lo=1, hi=0):
        super(LineInterval, self).__init__(lo, hi)

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                ((self.lo() == other.lo() and self.hi() == other.hi()) or
                (self.is_empty() and other.is_empty())))

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.__bounds)

    @classmethod
    def from_point_pair(cls, a, b):
        pass

    def contains(self, other):
        pass

    def interior_contains(self, other):
        pass

    def intersects(self, other):
        pass

    def interior_intersects(self, other):
        pass

    def union(self, other):
        pass

    def intersection(self, other):
        pass

    def expanded(self, radius):
        pass

    def get_center(self):
        pass

    def get_length(self):
        pass

    def is_empty(self):
        return self.lo() > self.hi()

    def approx_equals(self, other, max_error=1e-15):
        pass


class SphereInterval(Interval):
    """Interval in S1

    see :cpp:class:`S1Interval`
    """
    def __init__(self, lo=math.pi, hi=-math.pi, args_checked=False):
        if args_checked:
            super(SphereInterval, self).__init__(lo, hi)
        else:
            clamped_lo, clamped_hi = lo, hi
            if lo == -math.pi and hi != math.pi:
                clamped_lo = math.pi
            if hi == -math.pi and lo != math.pi:
                clamped_hi = math.pi

            super(SphereInterval, self).__init__(clamped_lo, clamped_hi)
        assert self.is_valid()

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                self.lo() == other.lo() and self.hi() == other.hi())

    def __ne__(self, other):
        return not self.__eq__(other)

    @classmethod
    def from_point_pair(cls, a, b):
        pass

    @classmethod
    def positive_distance(cls, a, b):
        pass

    @classmethod
    def full(cls):
        pass

    def is_full(self):
        pass

    def is_valid(self):
        return (math.fabs(self.lo()) <= math.pi and
                math.fabs(self.hi()) <= math.pi and
                not (self.lo() == -math.pi and self.hi() != math.pi) and
                not (self.hi() == -math.pi and self.lo() != math.pi))

    def is_inverted(self):
        pass

    def is_empty(self):
        return self.lo() - self.hi() == 2 * math.pi

    def get_center(self):
        pass

    def get_length(self):
        pass

    def complement(self):
        """Return the complement of the interior of the interval.

        An interval and its complement have the same boundary but do not share
        any interior values. The complement operator is not a bijection, since
        the complement of a singleton interval (containing a single value) is
        the same as the complement of an empty interval.
        """
        pass

    def approx_equals(self, other, max_error=1e-15):
        pass

    def fast_contains(self, other):
        pass

    def contains(self, other):
        pass

    def interior_contains(self, other):
        pass

    def intersects(self, other):
        pass

    def interior_intersects(self, other):
        pass

    def union(self, other):
        pass

    def intersection(self, other):
        pass

    def expanded(self, radius):
        pass

    def get_complement_center(self):
        pass

    def get_directed_hausdorff_distance(self, other):
        pass


class Cell(object):
    """Cell

    see :cpp:class:`S2Cell`
    """

    def __init__(self, cell_id=None):
        self.__uv = [[None, None], [None, None]]
        if cell_id is not None:
            self.__cell_id = cell_id
            face, i, j, orientation = cell_id.to_face_ij_orientation()
            ij = (i, j)
            self.__face = face
            self.__orientation = orientation
            self.__level = cell_id.level()

            cell_size = cell_id.get_size_ij()
            for ij_, uv_ in zip(ij, self.__uv):
                ij_lo = ij_ & -cell_size
                ij_hi = ij_lo + cell_size
                uv_[0] = CellId.st_to_uv((1.0 / CellId.MAX_SIZE) * ij_lo)
                uv_[1] = CellId.st_to_uv((1.0 / CellId.MAX_SIZE) * ij_hi)

    @classmethod
    def from_lat_lng(cls, lat_lng):
        pass

    @classmethod
    def from_point(cls, point):
        pass

    def __repr__(self):
        return '{}: face {}, level {}, orientation {}, id {}'.format(
            self.__class__.__name__, self.__face, self.__level,
            self.orientation(), self.__cell_id.id())

    @classmethod
    def from_face_pos_level(cls, face, pos, level):
        return cls(CellId.from_face_pos_level(face, pos, level))

    def id(self):
        pass

    def face(self):
        return self.__face

    def level(self):
        return self.__level

    def orientation(self):
        pass

    def is_leaf(self):
        return self.__level == CellId.MAX_LEVEL

    def get_edge(self, k):
        """the k-th edge

        Return the inward-facing normal of the great circle passing through
        the edge from vertex k to vertex k+1 (mod 4).  The normals returned
        by GetEdgeRaw are not necessarily unit length.
        """
        pass

    def get_edge_raw(self, k):
        pass

    def get_vertex(self, k):
        """Return the k-th vertex of the cell (k = 0,1,2,3).

        Vertices are returned in CCW order.
        The points returned by GetVertexRaw are not necessarily unit length.
        """
        pass

    def get_vertex_raw(self, k):
        pass

    def exact_area(self):
        """cell area in steradians accurate to 6 digits but slow to compute

        Return the area of this cell as accurately as possible.  This method is
        more expensive but it is accurate to 6 digits of precision even for
        leaf cells (whose area is approximately 1e-18).
        """
        pass

    def average_area(self):
        """cell area in steradians"""
        pass

    def approx_area(self):
        """approximate cell area in steradians accurate to within 3%

        For cells at level 5 or higher (cells with edge length 350km or
        smaller), it is accurate to within 0.1%.
        """
        pass

    def subdivide(self):
        pass

    def get_center(self):
        pass

    def get_center_raw(self):
        pass

    def contains(self, other):
        pass

    def may_intersect(self, cell):
        pass

    def get_latitude(self, i, j):
        pass

    def get_longitude(self, i, j):
        pass

    def get_cap_bound(self):
        pass

    def get_rect_bound(self):
        pass


class CellUnion(object):
    """Cell Union

    see :cpp:class:`S2CellUnion`
    """

    def __init__(self, cell_ids=None, raw=True):
        if cell_ids is None:
            self.__cell_ids = []
        else:
            self.__cell_ids = [cell_id
                               if isinstance(cell_id, CellId)
                               else CellId(cell_id)
                               for cell_id in cell_ids]
            if raw:
                self.normalize()

    def __eq__(self, other):
        return (isinstance(other, self.__class__) and
                self.__cell_ids == other.__cell_ids)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.__cell_ids)

    def __repr__(self):
        return '{}: {}'.format(self.__class__.__name__, self.__cell_ids)

    @classmethod
    def get_union(cls, x, y):
        pass

    @classmethod
    def get_intersection(cls, *args):
        pass

    def expand(self, *args):
        pass

    @classmethod
    def get_difference(cls, x, y):
        pass

    @classmethod
    def __get_difference(cls, cell_id, y, cell_ids):
        pass

    def num_cells(self):
        pass

    def cell_id(self, i):
        pass

    def cell_ids(self):
        pass

    def normalize(self):
        pass

    def denormalize(self, min_level, level_mod):
        pass

    def contains(self, *args):
        pass

    def intersects(self, *args):
        pass

    def get_rect_bound(self):
        """rectangular bound"""
        pass


FACE_CELLS = (Cell.from_face_pos_level(0, 0, 0),
              Cell.from_face_pos_level(1, 0, 0),
              Cell.from_face_pos_level(2, 0, 0),
              Cell.from_face_pos_level(3, 0, 0),
              Cell.from_face_pos_level(4, 0, 0),
              Cell.from_face_pos_level(5, 0, 0))


class RegionCoverer(object):
    """Region Coverer

    see :cpp:class:`S2RegionCoverer`
    """

    class Candidate(object):
        @property
        def num_children(self):
            pass

        def __lt__(self, other):
            if not hasattr(self, 'cell') or \
               not hasattr(other, 'cell'):
                raise NotImplementedError()
            return self.cell.id() < other.cell.id()

    def __init__(self):
        self.__min_level = 0
        self.__max_level = CellId.MAX_LEVEL
        self.__level_mod = 1
        self.__max_cells = 8
        self.__region = None
        self.__result = []
        self.__pq = []

    @property
    def min_level(self):
        pass

    @min_level.setter
    def min_level(self, value):
        pass

    @property
    def max_level(self):
        pass

    @max_level.setter
    def max_level(self, value):
        pass

    @property
    def level_mod(self):
        pass

    @level_mod.setter
    def level_mod(self, value):
        pass

    @property
    def max_cells(self):
        pass

    @max_cells.setter
    def max_cells(self, value):
        pass

    def get_covering(self, region):
        pass

    def get_interior_covering(self, region):
        pass

    def __new_candidate(self, cell):
        pass

    def __max_children_shift(self):
        pass

    def __expand_children(self, candidate, cell, num_levels):
        pass

    def __add_candidate(self, candidate):
        pass

    def __get_initial_candidates(self):
        pass

    def __get_covering(self, region):
        pass

    def __get_cell_union(self, region):
        pass

    def __get_interior_cell_union(self, region):
        pass

    @classmethod
    def flood_fill(cls, region, start):
        pass

    @classmethod
    def get_simple_covering(cls, region, start, level):
        pass
