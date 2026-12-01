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
# \brief Enumerates the atom and bond self-mappings (automorphism group) of a molecular graph.
# 
# The automorphism group of a molecular graph is the set of self-mappings (atom permutations and the induced bond permutations) that preserve the molecular graph structure under the configured atom and bond mapping constraints. %Atom and bond matching is configurable via bit masks composed by a bitwise-OR combination of the constants defined in class Chem.AtomPropertyFlag and Chem.BondPropertyFlag that are set using the methods setAtomPropertyFlags() and setBondPropertyFlags(), respectively. Found mappings are recorded as Chem.AtomBondMapping instances that can be accessed via index through the method getMapping() or iteration using the iterator pair returned by the methods begin() and end(). The method setFoundMappingCallback() allows to register a user-defined callback function that gets invoked whenever a new mapping has been found. The maximum number of stored solutions can be bounded by setMaxNumMappings() and stopSearch() allows an immediate abort of the search process. Furthermore, query &harr; target atom and bond mappings can be restricted to user-defined subsets by the methods addAtomMappingConstraint() and addBondMappingConstraint(), respectively.
# 
class AutomorphismGroupSearch(Boost.Python.instance):

    ##
    # \brief Constructs and initializes the <tt>AutomorphismGroupSearch</tt> instance for the specified atom and bond properties.
    # 
    # \param atom_flags Bitwise-OR combination of constants in class Chem.AtomPropertyFlag specifying the set of considered atomic properties.
    # \param bond_flags Bitwise-OR combination of constants in class Chem.BondPropertyFlag specifying the set of considered bond properties.
    # 
    def __init__(atom_flags: int = 12702, bond_flags: int = 30) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c AutomorphismGroupSearch instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c AutomorphismGroupSearch instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Specifies the atomic properties considered for atom matching during automorphism search.
    # 
    # \param flags Bitwise-OR combination of constants in class Chem.AtomPropertyFlag.
    # 
    def setAtomPropertyFlags(flags: int) -> None: pass

    ##
    # \brief Returns the atomic properties currently considered for atom matching.
    # 
    # \return The currently set bitwise-OR combination of constants in class Chem.AtomPropertyFlag.
    # 
    def getAtomPropertyFlags() -> int: pass

    ##
    # \brief Specifies the bond properties considered for bond matching during automorphism search.
    # 
    # \param flags Bitwise-OR combination of constants in class Chem.BondPropertyFlag.
    # 
    def setBondPropertyFlags(flags: int) -> None: pass

    ##
    # \brief Returns the bond properties currently considered for bond matching.
    # 
    # \return The currently set bitwise-OR combination of constants in class Chem.BondPropertyFlag.
    # 
    def getBondPropertyFlags() -> int: pass

    ##
    # \brief Specifies whether the identity mapping shall be included in the search results.
    # 
    # \param include If <tt>True</tt>, the identity mapping is also reported.
    # 
    def includeIdentityMapping(include: bool) -> None: pass

    ##
    # \brief Tells whether the identity mapping is included in the search results.
    # 
    # \return <tt>True</tt> if the identity mapping is included, and <tt>False</tt> otherwise.
    # 
    def identityMappingIncluded() -> bool: pass

    ##
    # \brief Searches for the possible atom/bond mappings in the automorphism group of the molecular graph <em>molgraph</em>.
    # 
    # The method will store all found mappings up to the maximum number of recorded mappings specified by setMaxNumMappings().
    # 
    # \param molgraph The molecular graph that has to be searched for automorphisms.
    # 
    # \return <tt>True</tt> if any mappings of the specified molecular graph have been found, and <tt>False</tt> otherwise. 
    # 
    # \note %Any atom/bond mappings that were recorded in a previous call to findMappings() will be discarded.
    # 
    def findMappings(molgraph: MolecularGraph) -> bool: pass

    ##
    # \brief Aborts a currently running findMappings() call.
    # 
    # Intended to be invoked from within the callback installed via setFoundMappingCallback() to stop the automorphism enumeration early.
    # 
    def stopSearch() -> None: pass

    ##
    # \brief Returns the number of atom/bond mappings that were recorded in the last call to findMappings().
    # 
    # \return The number of atom/bond mappings that were recorded in the last call to findMappings().
    # 
    def getNumMappings() -> int: pass

    ##
    # \brief Returns the stored Chem.AtomBondMapping instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Chem.AtomBondMapping instance to return.
    # 
    # \return The Chem.AtomBondMapping instance at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumMappings()).
    # 
    def getMapping(idx: int) -> AtomBondMapping: pass

    ##
    # \brief Returns the specified limit on the number of stored atom/bond mappings.
    # 
    # \return The specified maximum number of stored atom/bond mappings. 
    # 
    # \see setMaxNumMappings(), findMappings()
    # 
    def getMaxNumMappings() -> int: pass

    ##
    # \brief Allows to specify a limit on the number of stored atom/bond mappings.
    # 
    # In a call to findMappings() the automorphism search will terminate as soon as the specified maximum number of stored atom/bond mappings has been reached. A previously set limit on the number of mappings can be disabled by providing zero for the value of <em>max_num_mappings</em>.
    # 
    # \param max_num_mappings The maximum number of atom/bond mappings to store.
    # 
    # \note By default, no limit is imposed on the number of stored mappings.
    # 
    def setMaxNumMappings(max_num_mappings: int) -> None: pass

    ##
    # \brief Clears all previously defined atom mapping constraints.
    # 
    # \see addAtomMappingConstraint()
    # 
    def clearAtomMappingConstraints() -> None: pass

    ##
    # \brief Adds a constraint on the allowed atom mappings.
    # 
    # By default, an atom can be mapped to any valid other atom. When this method gets called for a particular atom pair (specified by <em>atom1_idx</em> and <em>atom2_idx</em>), a future search will report only those solutions which feature the specified mapping of the two atoms. Multiple calls to addAtomMappingConstraint() for a particular atom enlarges the set of valid mapping solutions.
    # 
    # \param atom1_idx The index of the first atom.
    # \param atom2_idx The index of the second atom.
    # 
    def addAtomMappingConstraint(atom1_idx: int, atom2_idx: int) -> None: pass

    ##
    # \brief Clears all previously defined bond mapping constraints.
    # 
    # \see addBondMappingConstraint()
    # 
    def clearBondMappingConstraints() -> None: pass

    ##
    # \brief Adds a constraint on the allowed bond mappings.
    # 
    # By default, an bond can be mapped to any valid other bond. When this method gets called for a particular bond pair (specified by <em>bond1_idx</em> and <em>bond2_idx</em>), a future search will report only those solutions which feature the specified mapping of the two bonds. Multiple calls to addBondMappingConstraint() for a particular bond enlarges the set of valid mapping solutions.
    # 
    # \param bond1_idx The index of the first bond.
    # \param bond2_idx The index of the second bond.
    # 
    def addBondMappingConstraint(bond1_idx: int, bond2_idx: int) -> None: pass

    ##
    # \brief Sets a callback function that is invoked for every atom/bond mapping found during findMappings().
    # 
    # Returning <tt>False</tt> from the function discards the found mapping (will not be part of the search results).
    # 
    # \param func The new callback function.
    # 
    def setFoundMappingCallback(func: BoolMolecularGraphAtomBondMappingFunctor) -> None: pass

    ##
    # \brief Returns the currently installed callback function invoked for every found atom/bond mapping.
    # 
    # \return The installed callback function.
    # 
    def getFoundMappingCallback() -> BoolMolecularGraphAtomBondMappingFunctor: pass

    ##
    # \brief Returns the stored Chem.AtomBondMapping instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Chem.AtomBondMapping instance to return.
    # 
    # \return The Chem.AtomBondMapping instance at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumMappings()).
    # 
    def __getitem__(idx: int) -> AtomBondMapping: pass

    ##
    # \brief Returns the number of atom/bond mappings that were recorded in the last call to findMappings().
    # 
    # \return The number of atom/bond mappings that were recorded in the last call to findMappings().
    # 
    def __len__() -> int: pass

    objectID = property(getObjectID)

    atomPropertyFlags = property(getAtomPropertyFlags, setAtomPropertyFlags)

    bondPropertyFlags = property(getBondPropertyFlags, setBondPropertyFlags)

    incIdentityMapping = property(identityMappingIncluded, includeIdentityMapping)

    numMappings = property(getNumMappings)

    maxNumMappings = property(getMaxNumMappings, setMaxNumMappings)

    foundMappingCallback = property(getFoundMappingCallback, setFoundMappingCallback)
