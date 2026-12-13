from emulateur_graphique.Point import Point
from emulateur_graphique.Vector import Vector


# -----------------------------------------
#  UTILITAIRES
# -----------------------------------------

def create_vector(x, y):
    return Vector(Point(0,0),Point(x,y))

def assert_close(value, expected, tolerance=1e-9):

    assert abs(value-expected) <= tolerance ,(
        f"Valeur obtenue  :{value}"
        f"Valeur attendue :{expected}"
    )

def assert_raise(exception_type, function, *args):
    try:
        function(*args)
    except exception_type:
        return
    except Exception as error:
        raise AssertionError(
            f"Exception attendue :{exception_type.__name__}"
            f"Exception obtenue  : {type(error).__name__}"
        ) from error
    raise AssertionError(
        f"Aucune exception levée."
        f"Exeption attendue :{exception_type.__name__}"
    )

# -------------------------------------------------
# Constructeurs et Validations
# -------------------------------------------------

def test_constructor():

    vector = Vector(Point(2,3), Point(7,8))

    assert vector.x == 5
    assert vector.y == 5

def test_invalid_constructor():

    assert_raise(TypeError,Vector,None,Point(1,1))
    assert_raise(TypeError, Vector,Point(1, 1),None)

def test_properties():

    vector = create_vector(3,4)
    assert vector.x == 3
    assert vector.y == 4

    assert_raise(AttributeError,setattr,vector,"x",10)

# -------------------------------------------------
# Calculs mathématiques
# -------------------------------------------------

def test_norm():

    vector = create_vector(3,4)

    assert vector.norm() == 5

def test_determinant():

    u = create_vector(2,3)
    v = create_vector(4,1)

    # det = 2*1 -3*4 = -10

    assert u.determinant(v) == -10

def test_scalar_product():

    u = create_vector(2, 3)
    v = create_vector(4, 1)

    # ps =  2*4 +3*1 = 11

    assert u.scalar_product(v) == 11


# -------------------------------------------------
# les relations géométriques
# -------------------------------------------------

def test_is_colinear():
    u = create_vector(2, 2)
    v = create_vector(4, 4)
    w = create_vector(2, 3)

    assert u.is_colinear(v)
    assert not u.is_colinear(w)

def test_is_orthogonal():

    u = create_vector(2, 0)
    v = create_vector(0, 4)
    w = create_vector(1, 1)

    assert u.is_orthogonal(v)
    assert not u.is_orthogonal(w)

def test_has_same_direction():

    u = create_vector(2, 2)
    v = create_vector(4, 4)
    w = create_vector(-2, -2)
    t = create_vector(2, 3)

    assert u.has_same_direction(v)
    assert u.has_same_direction(w)
    assert not u.has_same_direction(t)

def test_has_same_senses():

    u = create_vector(2, 2)
    v = create_vector(4, 4)
    w = create_vector(-2, -2)
    t = create_vector(1, 2)

    assert u.has_same_sense(v)
    assert not u.has_same_sense(w)
    assert not u.has_same_sense(t)

def test_zero_vector():

    zero = create_vector(0,0)
    vector = create_vector(2,2)

    assert not zero.is_colinear(vector)
    assert not zero.is_orthogonal(vector)

    assert not zero.has_same_direction(vector)
    assert not zero.has_same_sense(vector)

# -------------------------------------------------
# Direction
# -------------------------------------------------

def test_get_direction():

    cases = [((1,0), 0),
             ((0,1), 90),
             ((-1,0), 180),
             ((0,-1), 270),
             ((1,-1), 315),
             ((1,1), 45)]

    for coordinates,expected in cases:
        vector = create_vector(coordinates[0],coordinates[1])

        assert_close(vector.get_direction(),expected)

def test_get_direction_zero_vector():
    vector = create_vector(0,0)

    assert_raise(ValueError,vector.get_direction)

# -------------------------------------------------
# Tolérance Numérique
# -------------------------------------------------

def test_colinear_with_tolerance():

    u = create_vector(1,0)
    v = create_vector(1, 1e-10)

    assert u.is_colinear(v)

def test_orthogonal_with_tolerance():
    u = create_vector(1, 0)
    v = create_vector( 1e-10,1)

    assert u.is_orthogonal(v)

def test_colinear_outside_tolerance():
    u = create_vector(1, 0)
    v = create_vector(1, 1e-6)

    assert not u.is_colinear(v)

# -------------------------------------------------
# Transformation
# -------------------------------------------------

def test_rotate():

    u = create_vector(1,0)

    v = u.rotate(90)

    assert_close(v.x,0)
    assert_close(v.y,1)


def test_rotate_180():
    u = create_vector(1, 0)

    v = u.rotate(180)

    assert_close(v.x, -1)
    assert_close(v.y, 0)

def test_rotate_original_unchanged():
    u = create_vector(1, 0)

    v = u.rotate(90)

    assert u.x == 1
    assert u.y == 0

def test_rotate_invalide_parameter():
    u = create_vector(1, 0)

    assert_raise(TypeError,u.rotate,"90")

def test_scale():

    u = create_vector(2,3)
    v = u.scale(2)

    assert v.x == 4
    assert v.y == 6


def test_scale_negative():
    u = create_vector(2, 3)
    v = u.scale(-1)

    assert v.x == -2
    assert v.y == -3

def test_scale_zero():
    u = create_vector(2, 3)
    v = u.scale(0)

    assert v.x == 0
    assert v.y == 0

def test_scale_original_unchanged():

    u = create_vector(2, 3)
    v = u.scale(2)

    assert u.x == 2
    assert u.y == 3

    assert v is not u

def test_scale_invalid_parameter():

    u = create_vector(2, 3)

    assert_raise(TypeError,u.scale,"2")

# -------------------------------------------------
# Egalité
# -------------------------------------------------

def test_equality():

    u = create_vector(2,3)
    v = create_vector(2,3)
    w = create_vector(3,2)

    assert u == v
    assert u != w
    assert u != Point(2,3)

# -------------------------------------------------
# Lancement des tests
# -------------------------------------------------

def run_all_tests():

    tests = [
        test_constructor,
        test_invalid_constructor,
        test_properties,
        test_norm,
        test_determinant,
        test_scalar_product,
        test_is_colinear,
        test_is_orthogonal,
        test_has_same_direction,
        test_has_same_senses,
        test_zero_vector,
        test_get_direction,
        test_get_direction_zero_vector,
        test_colinear_with_tolerance,
        test_orthogonal_with_tolerance,
        test_colinear_outside_tolerance,
        test_rotate,
        test_rotate_180,
        test_rotate_original_unchanged,
        test_rotate_invalide_parameter,
        test_scale,
        test_scale_negative,
        test_scale_zero,
        test_scale_original_unchanged,
        test_scale_invalid_parameter,
        test_equality
    ]

    success = 0
    failures = 0

    print("\n================ TESTS VECTOR ===============\n")

    for test in tests:

        try:
            test()
            success += 1
            print(f"[OK] {test.__name__}")
        except Exception as error:
            failures += 1
            print(f"[ECHEC] {test.__name__}")
            print(f"  {error}")

    print("\n============ BILAN ===============")
    print(f"Tests réussis :{success}")
    print(f"Tests échoués :{failures}")
    print(f"Total         :{len(tests)}")

    return failures == 0

if __name__ == "__main__":
    run_all_tests()







