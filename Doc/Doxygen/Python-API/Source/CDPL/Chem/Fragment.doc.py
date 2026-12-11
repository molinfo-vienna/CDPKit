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
# \brief Concrete implementation of the Chem.MolecularGraph interface that stores references to arbitrary Chem.Atom and Chem.Bond instances.
# 
# Atoms and bonds can be added via addAtom() / addBond() and removed via removeAtom() / removeBond(). Adding a bond also adds its end atoms if not yet present in the fragment. Removing an atom automatically removes any referenced incident bonds. Unlike a Chem.Molecule instance, a <tt>Fragment</tt> instance does not own its atoms and bonds. It is typically used to represent substructures comprising atoms and bonds that live elsewhere.
# 
# \note Since <tt>Fragment</tt> does not own the referenced atoms or bonds they must outlive any <tt>Fragment</tt> instance that references them!
# 
class Fragment(MolecularGraph):

    ##
    # \brief Mutable sequence of Chem.Atom objects.
    # 
    class AtomSequence(Boost.Python.instance):

        ##
        # \brief Returns the number of atoms.
        # 
        # \return The number of atoms.
        # 
        def __len__() -> int: pass

        ##
        # \brief Returns the atom at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the atom to return.
        # 
        # \return The atom at the specified index. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        def __getitem__(idx: int) -> Atom: pass

        ##
        # \brief Removes the atom at index <em>idx</em>.
        # 
        # If the specified atom is connected to any other atoms of the fragment, the connecting bonds will also be removed.
        # 
        # \param idx The zero-based index of the atom to remove.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        def __delitem__(idx: int) -> None: pass

        ##
        # \brief Tells whether the specified atom is part of the atom sequence.
        # 
        # \param atom The atom to look for.
        # 
        # \return <tt>True</tt> if <em>atom</em> is part of the sequence, and <tt>False</tt> otherwise.
        # 
        def __contains__(atom: Atom) -> bool: pass

    ##
    # \brief Mutable sequence of Chem.Bond objects.
    # 
    class BondSequence(Boost.Python.instance):

        ##
        # \brief Returns the number of bonds.
        # 
        # \return The number of bonds.
        # 
        def __len__() -> int: pass

        ##
        # \brief Returns the bond at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the bond to return.
        # 
        # \return The bond at the specified index. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        def __getitem__(idx: int) -> Bond: pass

        ##
        # \brief Removes the bond at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the bond to remove.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        def __delitem__(idx: int) -> None: pass

        ##
        # \brief Tells whether the specified bond is part of the bond sequence.
        # 
        # \param bond The bond to look for.
        # 
        # \return <tt>True</tt> if <em>bond</em> is part of the sequence, and <tt>False</tt> otherwise.
        # 
        def __contains__(bond: Bond) -> bool: pass

    ##
    # \brief Constructs an empty <tt>Fragment</tt> instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Constructs a copy of the <tt>Fragment</tt> instance <em>frag</em>.
    # 
    # \param frag The other <tt>Fragment</tt> instance to copy.
    # 
    def __init__(frag: Fragment) -> None: pass

    ##
    # \brief Constructs a <tt>Fragment</tt> instance storing the atoms, bonds and properties of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The Chem.MolecularGraph instance providing the atoms, bonds and properties to store.
    # 
    def __init__(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by the atoms, bonds and properties of the fragment <em>frag</em>.
    # 
    # \param frag The fragment to copy.
    # 
    # \return \a self.
    # 
    def assign(frag: Fragment) -> Fragment: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by the atoms, bonds and properties of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph providing the atoms, bonds and properties to copy.
    # 
    # \return \a self.
    # 
    def assign(molgraph: MolecularGraph) -> Fragment: pass

    ##
    # \brief Extends the fragment by the specified atom.
    # 
    # \param atom The atom to add.
    # 
    # \return <tt>True</tt> if the atom was not already a part of the fragment, and <tt>False</tt> otherwise.
    # 
    def addAtom(atom: Atom) -> bool: pass

    ##
    # \brief Removes the atom at index <em>idx</em>.
    # 
    # If the specified atom is connected to any other atoms of the fragment, the connecting bonds will also be removed.
    # 
    # \param idx The zero-based index of the atom to remove.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumAtoms()).
    # 
    def removeAtom(idx: int) -> None: pass

    ##
    # \brief Removes the specified atom.
    # 
    # If the specified atom is connected to any other atoms of the fragment, the connecting bonds will also be removed.
    # 
    # \param atom The atom to remove.
    # 
    # \return <tt>True</tt> if the atom was part of the fragment and has been removed, and <tt>False</tt> otherwise.
    # 
    def removeAtom(atom: Atom) -> bool: pass

    ##
    # \brief Extends the fragment by the specified bond.
    # 
    # If the atoms of the bond are not already part of the fragment, they will be added automatically.
    # 
    # \param bond The bond to add.
    # 
    # \return <tt>True</tt> if the bond was not already a part of the fragment, and <tt>False</tt> otherwise.
    # 
    def addBond(bond: Bond) -> bool: pass

    ##
    # \brief Removes the bond at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the bond to remove.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumBonds()).
    # 
    def removeBond(idx: int) -> None: pass

    ##
    # \brief Removes the specified bond.
    # 
    # \param bond The bond to remove.
    # 
    # \return <tt>True</tt> if the bond was removed, and <tt>False</tt> otherwise.
    # 
    def removeBond(bond: Bond) -> bool: pass

    ##
    # \brief Removes all atoms and bonds.
    # 
    def clear() -> None: pass

    ##
    # \brief Exchanges the atoms, bonds and properties of this fragment with the atoms, bonds and properties of the fragment <em>frag</em>.
    # 
    # \param frag The fragment the atoms, bonds and properties get exchanged with.
    # 
    def swap(frag: Fragment) -> None: pass

    ##
    # \brief Returns the associated atom sequence.
    # \return The associated atom sequence.
    # 
    def getAtoms() -> AtomSequence: pass

    ##
    # \brief Returns the associated bond sequence.
    # \return The associated bond sequence.
    # 
    def getBonds() -> BondSequence: pass

    ##
    # \brief Reserves storage for at least <em>num_atoms</em> atom references to avoid reallocations on subsequent additions.
    # 
    # \param num_atoms The minimum number of atom references to accommodate.
    # 
    def reserveMemoryForAtoms(num_atoms: int) -> None: pass

    ##
    # \brief Reserves storage for at least <em>num_bonds</em> bond references to avoid reallocations on subsequent additions.
    # 
    # \param num_bonds The minimum number of bond references to accommodate.
    # 
    def reserveMemoryForBonds(num_bonds: int) -> None: pass

    ##
    # \brief Returns the value of the property specified by <em>key</em>.
    # 
    # If an entry for the specified property exists, the stored value will be returned. Otherwise a Base.ItemNotFound exception will be thrown.
    # 
    # \param key The key of the property value to return.
    # 
    # 
    # \return The stored property value. 
    # 
    # \throw Base.ItemNotFound if an entry for the requested property value does not exist.
    # 
    def __getitem__(key: Base.LookupKey) -> Base.Any: pass

    ##
    # \brief Tells whether or not a value has been assigned to the property specified by <em>key</em>.
    # 
    # \param key The key of the property.
    # 
    # \return <tt>True</tt> if a value has been assigned to the specified property, and <tt>False</tt> otherwise.
    # 
    def __contains__(key: Base.LookupKey) -> bool: pass

    ##
    # \brief Tells whether the specified atom is part of the atom sequence.
    # 
    # \param atom The atom to look for.
    # 
    # \return <tt>True</tt> if <em>atom</em> is part of the sequence, and <tt>False</tt> otherwise.
    # 
    def __contains__(atom: Atom) -> bool: pass

    ##
    # \brief Tells whether the specified bond is part of the bond sequence.
    # 
    # \param bond The bond to look for.
    # 
    # \return <tt>True</tt> if <em>bond</em> is part of the sequence, and <tt>False</tt> otherwise.
    # 
    def __contains__(bond: Bond) -> bool: pass

    ##
    # \brief Sets the value of the property specified by <em>key</em> to <em>val</em>.
    # 
    # If <em>val</em> is \c None, and a property entry for <em>key</em> exists, the entry gets erased (equivalent to removeProperty() with <em>key</em> as argument).
    # 
    # \param key The key of the property value to assign or remove.
    # \param val The value of the property.
    # 
    def __setitem__(key: Base.LookupKey, val: Base.Any) -> None: pass

    ##
    # \brief Removes the entry for the property specified by <em>key</em>.
    # 
    # \param key The key of the property entry to remove.
    # 
    # \return <tt>True</tt> if an entry for <em>key</em> could be found and was removed, and <tt>False</tt> otherwise.
    # 
    def __delitem__(key: Base.LookupKey) -> bool: pass

    ##
    # \brief Returns the number of property entries.
    # 
    # \return The number of property entries.
    # 
    def __len__() -> int: pass

    ##
    # \brief Extends the current set of atoms and bonds by the atoms and bonds of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph providing the atoms and bonds to add.
    # 
    # \return \a self. 
    # 
    # \note Does not affect any properties.
    # 
    def __iadd__(molgraph: MolecularGraph) -> Fragment: pass

    ##
    # \brief Removes the atoms and bonds referenced by the molecular graph <em>molgraph</em> from this <tt>Fragment</tt> instance.
    # 
    # \param molgraph The molecular graph providing the atoms and bonds to remove.
    # 
    # \return \a self. 
    # 
    # \note Does not affect any properties if <tt>this != &molgraph</tt>.
    # 
    def __isub__(molgraph: MolecularGraph) -> Fragment: pass

    atoms = property(getAtoms)

    bonds = property(getBonds)
