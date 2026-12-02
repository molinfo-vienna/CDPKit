#
# This file is part of the Chemical Data Processing Toolkit
#
# Copyright (C) Thomas Seidel <thomas.seidel@univie.ac.at>
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public
# License as published by the Free Software Foundation; either
# version 2 of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this program; see the file COPYING. If not, write to
# the Free Software Foundation, Inc., 59 Temple Place - Suite 330,
# Boston, MA 02111-1307, USA.
#

##
# \brief Computes 64-bit hash codes that are characteristic for the topology of a molecular graph and the properties of its atoms and bonds.
# 
# The algorithm assigns initial seeds to each atom and bond through user-replaceable functors, iteratively propagates the seeds over the graph topology in the spirit of Morgan-style extended connectivity hashing, and finally folds the per-atom hash codes into a single 64-bit unsigned integer result via an SHA-style mixing step. The default seed functors (DefAtomHashSeedFunctor, DefBondHashSeedFunctor) take into account the property flags specified by the static constants HashCodeCalculator.DEF_ATOM_PROPERTY_FLAGS and HashCodeCalculator.DEF_BOND_PROPERTY_FLAGS, respectively.
# 
# \see [\ref MHASH]
# 
class HashCodeCalculator(Boost.Python.instance):

    ##
    # \brief Default functor for the generation of atom hash seeds.
    # 
    class DefAtomHashSeedFunctor(Boost.Python.instance):

        ##
        # \brief Constructs the <tt>DefAtomHashSeedFunctor</tt> instance for the specified set of atomic properties.
        # 
        # The <em>flags</em> argument is a bitwise-OR combination of the constants defined in class Chem.AtomPropertyFlag. Supported property flags are:
        #  - Chem.AtomPropertyFlag.TYPE
        #  - Chem.AtomPropertyFlag.ISOTOPE
        #  - Chem.AtomPropertyFlag.H_COUNT
        #  - Chem.AtomPropertyFlag.FORMAL_CHARGE
        #  - Chem.AtomPropertyFlag.AROMATICITY
        #  - and Chem.AtomPropertyFlag.CIP_CONFIGURATION
        # 
        # \param calc The <tt>HashCodeCalculator</tt> instance that 'owns' the functor object.
        # \param flags Specifies the set of considered atomic properties.
        # 
        def __init__(calc: HashCodeCalculator, flags: int = 159) -> None: pass

        ##
        # \brief Generates an initial hash code value (seed) for the specified atom.
        # 
        # The generated hash seed depends on the set of considered atomic properties that has been specified in the constructor.
        # 
        # \param atom The atom for which to generate the initial hash code.
        # 
        # \return The generated atom hash seed.
        # 
        def __call__(atom: Atom) -> int: pass

    ##
    # \brief Default functor for the generation of bond hash seeds.
    # 
    class DefBondHashSeedFunctor(Boost.Python.instance):

        ##
        # \brief Constructs the <tt>DefBondHashSeedFunctor</tt> instance for the specified set of bond properties.
        # 
        # The <em>flags</em> argument is a bitwise-OR combination of the constants defined in class Chem.BondPropertyFlag. Supported property flags are:
        #  - Chem.BondPropertyFlag.ORDER
        #  - Chem.BondPropertyFlag.TOPOLOGY
        #  - Chem.BondPropertyFlag.AROMATICITY
        #  - and Chem.BondPropertyFlag.CIP_CONFIGURATION
        # 
        # \param flags Specifies the set of considered bond properties.
        # 
        def __init__(flags: int = 15) -> None: pass

        ##
        # \brief Generates an initial hash code value (seed) for the specified bond.
        # 
        # The generated hash seed depends on the set of considered bond properties that has been specified in the constructor.
        # 
        # \param bond The bond for which to generate the initial hash code.
        # 
        # \return The generated bond hash seed.
        # 
        def __call__(bond: Bond) -> int: pass

    ##
    # \brief Specifies the default set of atomic properties considered in the generation of initial atom hash codes by HashCodeCalculator.DefAtomHashSeedFunction.
    # 
    DEF_ATOM_PROPERTY_FLAGS = 159

    ##
    # \brief Specifies the default set of bond properties considered in the generation of initial bond hash codes by HashCodeCalculator.DefBondHashSeedFunction.
    # 
    DEF_BOND_PROPERTY_FLAGS = 15

    ##
    # \brief Constructs the <tt>HashCodeCalculator</tt> instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Constructs the <tt>HashCodeCalculator</tt> instance and calculates the hash code of the molecular graph <em>molgraph</em>.
    # 
    # The calculated hash code can be retrieved by a call to getResult().
    # 
    # \param molgraph The molecular graph for which the hash code has to be calculated.
    # 
    def __init__(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c HashCodeCalculator instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c HashCodeCalculator instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Allows to specify a custom function for the generation of initial atom hash codes.
    # 
    # \param func The new atom hash seed function.
    # 
    # \note By default, atom hash seeds are generated by HashCodeCalculator.DefAtomHashSeedFunctor.
    # 
    def setAtomHashSeedFunction(func: SizeTypeAtomFunctor) -> None: pass

    ##
    # \brief Allows to specify a custom function for the generation of initial bond hash codes.
    # 
    # \param func The new bond hash seed function.
    # 
    # \note By default, bond hash seeds are generated by HashCodeCalculator.DefBondHashSeedFunctor.
    # 
    def setBondHashSeedFunction(func: UInt64BondFunctor) -> None: pass

    ##
    # \brief Calculates the hash code of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph for which to calculate the hash code.
    # 
    # \return The hash code of the molecular graph <em>molgraph</em>.
    # 
    def calculate(molgraph: MolecularGraph) -> int: pass

    ##
    # \brief Returns the result of the last hash code calculation.
    # 
    # \return The result of the last hash code calculation, or zero if a calculation has not yet been performed.
    # 
    def getResult() -> int: pass

    ##
    # \brief Calculates the hash code of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph for which to calculate the hash code.
    # 
    # \return The hash code of the molecular graph <em>molgraph</em>.
    # 
    def __call__(molgraph: MolecularGraph) -> int: pass

    objectID = property(getObjectID)

    result = property(getResult)
