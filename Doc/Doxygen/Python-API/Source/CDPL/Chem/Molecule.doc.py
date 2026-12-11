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
# \brief Abstract base class representing a mutable molecular graph that owns and manages its atoms and bonds.
# 
# Extends the Chem.MolecularGraph interface with editing methods (addAtom(), addBond(), removeAtom(), removeBond(), copy(), append(), remove()) and supports a global registry of copy postprocessing functions invoked after copying/append operations to properly transform properties referencing atoms and bonds of the source molecular graph.
# 
class Molecule(MolecularGraph):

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
        # If the specified atom is connected to any other atoms of the molecule then the connecting bonds will also be removed.
        # 
        # \param idx The index of the atom to remove.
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
    # \brief Contructs the \c Molecule instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Reserves memory for <em>num_atoms</em> atoms.
    # 
    # Allows implementors to speed up the creation of molecules with a known large number of atoms.
    # 
    # \param num_atoms The expected number of atoms for which memory shall be allocated in advance.
    # 
    def reserveMemoryForAtoms(num_atoms: int) -> None: pass

    ##
    # \brief Reserves memory for <em>num_bonds</em> bonds.
    # 
    # Allows implementors to speed up the creation of molecules with a known large number of bonds.
    # 
    # \param num_bonds The expected number of bonds for which memory shall be allocated in advance.
    # 
    def reserveMemoryForBonds(num_bonds: int) -> None: pass

    ##
    # \brief Removes all atoms and bonds and clears all properties of the molecule.
    # 
    def clear() -> None: pass

    ##
    # \brief Creates a new atom and adds it to the molecule.
    # 
    # Note that this method does not create any bonds - the returned atom is always unconnected.
    # 
    # \return The newly created atom.
    # 
    def addAtom() -> Atom: pass

    ##
    # \brief Creates a new or returns an already existing bond between the atoms specified by <em>atom1_idx</em> and <em>atom2_idx</em>.
    # 
    # If a bond between the specified atoms already exists then the existing bond will be returned. If a bond does not yet exist, a new bond will be created. The atom specified by <em>atom1_idx</em> becomes the start atom and the atom specified by <em>atom2_idx</em> the end atom of the newly created bond.
    # 
    # \param atom1_idx The zero-based index of the first atom of the bond.
    # \param atom2_idx The zero-based index of the second atom of the bond.
    # 
    # \return The newly created or already existing bond between the specified atoms. 
    # 
    # \throw Base.IndexError if <em>atom1_idx</em> and/or <em>atom2_idx</em> is not in the range [0, getNumAtoms()).
    # 
    def addBond(atom1_idx: int, atom2_idx: int) -> Bond: pass

    ##
    # \brief Removes the atom at index <em>idx</em>.
    # 
    # If the specified atom is connected to any other atoms of the molecule then the connecting bonds will also be removed.
    # 
    # \param idx The index of the atom to remove.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumAtoms()).
    # 
    def removeAtom(idx: int) -> None: pass

    ##
    # \brief Removes the bond at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the bond to remove.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumBonds()).
    # 
    def removeBond(idx: int) -> None: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by a copy of the atoms, bonds and properties of the molecule <em>mol</em>.
    # 
    # \param mol The molecule to copy.
    # 
    def copy(mol: Molecule) -> None: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by a copy of the atoms, bonds and properties of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph providing the atoms, bonds and properties to copy.
    # 
    def copy(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Extends the current set of atoms and bonds by a copy of the atoms and bonds of the molecule <em>mol</em>.
    # 
    # \param mol The molecule providing the atoms and bonds to append.
    # 
    # \note Does not affect any properties.
    # 
    def append(mol: Molecule) -> None: pass

    ##
    # \brief Extends the current set of atoms and bonds by a copy of the atoms and bonds of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The molecular graph providing the atoms and bonds to append.
    # 
    # \note Does not affect any properties.
    # 
    def append(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Removes atoms and bonds referenced by the molecular graph <em>molgraph</em> that are part of this <tt>Molecule</tt> instance.
    # 
    # \param molgraph The molecular graph specifying the atoms and bonds to remove.
    # 
    # \note Does not affect any properties if \c self is not identical with \a molgraph.
    # 
    def remove(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by a copy of the atoms, bonds and properties of the molecule <em>mol</em>.
    # 
    # Internally calls copy() to perform the actual work.
    # 
    # \param mol The molecule to copy.
    # 
    # \return \a self.
    # 
    def assign(mol: Molecule) -> Molecule: pass

    ##
    # \brief Replaces the current set of atoms, bonds and properties by a copy of the atoms, bonds and properties of the molecular graph <em>molgraph</em>.
    # 
    # Internally calls copy() to perform the actual work.
    # 
    # \param molgraph The Chem.MolecularGraph instance providing the atoms and bonds to copy.
    # 
    # \return \a self.
    # 
    def assign(molgraph: MolecularGraph) -> Molecule: pass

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
    # \brief Registers a new copy postprocessing function in the global registry.
    # 
    # Registered functions are invoked in registration order typically after copy/append operations that populate a Chem.Molecule instance with atoms and bonds from a source Chem.MolecularGraph instance.
    # 
    # \param func The callback function to register.
    # 
    @staticmethod
    def registerCopyPostprocessingFunction(func: VoidMoleculeMolecularGraphFunctor) -> None: pass

    ##
    # \brief Invokes all registered copy postprocessing functions on this molecule with <em>src_molgraph</em> as the source molecular graph.
    # 
    # \param src_molgraph The source molecular graph that provided the copied atoms and bonds.
    # 
    def invokeCopyPostprocessingFunctions(src_molgraph: MolecularGraph) -> None: pass

    def getAtom(idx: int) -> Atom: pass

    def containsAtom(atom: Atom) -> bool: pass

    def getAtomIndex(atom: Atom) -> int: pass

    def getNumAtoms() -> int: pass

    def orderAtoms(func: BoolAtom2Functor) -> None: pass

    def getEntity(idx: int) -> Entity3D: pass

    def getNumEntities() -> int: pass

    def getBond(idx: int) -> Bond: pass

    def containsBond(bond: Bond) -> bool: pass

    def orderBonds(func: BoolBond2Functor) -> None: pass

    def getBondIndex(bond: Bond) -> int: pass

    def getNumBonds() -> int: pass

    ##
    # \brief Returns the serialized state of the \c Molecule instance.
    # \return The serialized state of the \c Molecule instance.
    # 
    def __getstate__() -> tuple: pass

    ##
    # \brief Extends the current set of atoms and bonds by a copy of the atoms and bonds of the molecule <em>mol</em>.
    # 
    # Internally calls append() to perform the actual work.
    # 
    # \param mol The molecule providing the atoms and bonds to append.
    # 
    # \return \a self.
    # 
    def __iadd__(mol: Molecule) -> Molecule: pass

    ##
    # \brief Extends the current set of atoms and bonds by a copy of the atoms and bonds of the molecular graph <em>molgraph</em>.
    # 
    # Internally calls append() to perform the actual work.
    # 
    # \param molgraph The Chem.MolecularGraph instance providing the atoms and bonds to append.
    # 
    # \return \a self.
    # 
    def __iadd__(molgraph: MolecularGraph) -> Molecule: pass

    ##
    # \brief Removes atoms and bonds referenced by the molecular graph <em>molgraph</em> that are part of this <tt>Molecule</tt> instance.
    # 
    # Internally calls remove() to perform the actual work.
    # 
    # \param molgraph The Chem.MolecularGraph instance specifying the atoms and bonds to remove.
    # 
    # \return \a self.
    # 
    def __isub__(molgraph: MolecularGraph) -> Molecule: pass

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
    # \brief Tells whether the specified bond is part of the bond sequence.
    # 
    # \param bond The bond to look for.
    # 
    # \return <tt>True</tt> if <em>bond</em> is part of the sequence, and <tt>False</tt> otherwise.
    # 
    def __contains__(bond: Bond) -> bool: pass

    ##
    # \brief Tells whether the specified atom is part of the atom sequence.
    # 
    # \param atom The atom to look for.
    # 
    # \return <tt>True</tt> if <em>atom</em> is part of the sequence, and <tt>False</tt> otherwise.
    # 
    def __contains__(atom: Atom) -> bool: pass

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

    atoms = property(getAtoms)

    bonds = property(getBonds)
