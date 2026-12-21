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
# \brief Enumerates the stereoisomers of a molecular graph by flipping the configurations of selected atom and bond stereocenters.
# 
# After calling setup() for an input molecular graph, each call to generate() yields the next stereoisomer (encoded as per-atom and per-bond StereoDescriptor arrays accessible via getAtomDescriptors() / getBondDescriptors()). generate() returns <tt>False</tt> when the enumeration is exhausted. %Atom and bond predicates plus a number of inclusion flags control which stereocenters are enumerated.
# 
# \since 1.1
# 
class StereoisomerGenerator(Boost.Python.instance):

    ##
    # \brief Array of Chem.StereoDescriptor instances (one per atom or one per bond of the input molecular graph).
    # 
    class StereoDescriptorArray(Boost.Python.instance):

        ##
        # \brief Creates an empty array.
        # 
        def __init__() -> None: pass

        ##
        # \brief Contructs a copy of the \c StereoDescriptorArray instance \a array.
        # \param array The \c StereoDescriptorArray instance to copy.
        # 
        def __init__(array: StereoDescriptorArray) -> None: pass

        ##
        # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
        # 
        # Different Python \c StereoDescriptorArray instances may reference the same underlying C++ class instance. The commonly used Python expression
        # <tt>a is not b</tt> thus cannot tell reliably whether the two \c StereoDescriptorArray instances \e a and \e b reference different C++ objects. 
        # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
        # <tt>a.getObjectID() != b.getObjectID()</tt>.
        # 
        # \return The numeric ID of the internally referenced C++ class instance.
        # 
        def getObjectID() -> int: pass

        ##
        # \brief Returns the number of elements stored in the array.
        # 
        # \return The size of the array.
        # 
        def getSize() -> int: pass

        ##
        # \brief Tells whether the array is empty (<tt>getSize() == 0</tt>).
        # 
        # \return <tt>True</tt> if the array is empty, <tt>False</tt> otherwise.
        # 
        def isEmpty() -> bool: pass

        ##
        # \brief Inserts or erases elements at the end so that the size becomes <em>num_elem</em>.
        # 
        # \param num_elem The new size.
        # \param value The value for newly inserted elements.
        # 
        def resize(num_elem: int, value: StereoDescriptor) -> None: pass

        ##
        # \brief Preallocates memory for (at least) <em>num_elem</em> elements.
        # 
        # If <em>num_elem</em> is less than or equal to the current capacity, this call has no effect. Otherwise, it is a request for allocation of additional memory. If the request is successful, then the capacity is greater than or equal to <em>num_elem</em>. Otherwise, the capacity is unchanged. In either case, the number of elements will not change.
        # 
        # \param num_elem The number of elements to reserve memory for.
        # 
        # \see getCapacity()
        # 
        def reserve(num_elem: int) -> None: pass

        ##
        # \brief Returns the number of elements for which memory has been allocated.
        # 
        # The capacity is always greater than or equal to the number of currently stored elements.
        # 
        # \return The current capacity.
        # 
        def getCapacity() -> int: pass

        ##
        # \brief Erases all elements.
        # 
        def clear() -> None: pass

        ##
        # \brief Replaces the current state with a copy of the state of the \c StereoDescriptorArray instance \a array.
        # \param array The \c StereoDescriptorArray instance to copy.
        # \return \a self.
        # 
        def assign(array: StereoDescriptorArray) -> StereoDescriptorArray: pass

        ##
        # \brief This function fills the array with <em>num_elem</em> copies of the given <em>value</em>.
        # 
        # Note that the assignment completely changes the array and the new size is the same as the number of elements assigned. Old data will be lost.
        # 
        # \param num_elem The number of elements to be assigned.
        # \param value The value to be assigned.
        # 
        def assign(num_elem: int, value: StereoDescriptor) -> None: pass

        ##
        # \brief Adds a new element at the end of the array.
        # 
        # \param value The value of the new element.
        # 
        def addElement(value: StereoDescriptor) -> None: pass

        ##
        # \brief Adds the elements of \a values to the end of the array.
        # \param values The \c StereoDescriptorArray instance providing the elements to add.
        # 
        def addElements(values: StereoDescriptorArray) -> None: pass

        ##
        # \brief Inserts a new element before the location specified by the index <em>idx</em>.
        # 
        # \param idx The location where to insert the new element.
        # \param value The value of the element to insert.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()].
        # 
        def insertElement(idx: int, value: StereoDescriptor) -> None: pass

        ##
        # \brief Inserts <em>num_elem</em> copies of <em>value</em> before the location specified by the index <em>idx</em>.
        # 
        # \param idx The location where to insert the new elements.
        # \param num_elem The number of elements to insert.
        # \param value The value of the elements to insert.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()].
        # 
        def insertElements(idx: int, num_elem: int, value: StereoDescriptor) -> None: pass

        ##
        # \brief Insert the elements of \a values before the location specified by the index \a idx.
        # \param idx The zero-based insertion index.
        # \param values The \c StereoDescriptorArray instance providing the elements to insert.
        # \throw Base.IndexError if \a idx is not in the range [0, getSize()].
        # 
        def insertElements(idx: int, values: StereoDescriptorArray) -> None: pass

        ##
        # \brief Removes the last element of the array.
        # 
        # \throw Base.OperationFailed if the array is empty.
        # 
        def popLastElement() -> None: pass

        ##
        # \brief Removes the element at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the element to remove.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def removeElement(idx: int) -> None: pass

        ##
        # \brief Removes the elements at indices in the range <em>[begin_idx, end_idx)</em>.
        # \param begin_idx The zero-based index range start.
        # \param end_idx The zero-based index range end.
        # \throw Base.IndexError if \a begin_idx or \a end_idx is not in the range
        #        [0, getSize()] or \a end_idx < \a begin_idx.
        # 
        def removeElements(begin_idx: int, end_idx: int) -> None: pass

        ##
        # \brief Returns the first element of the array.
        # 
        # \return The first element. 
        # 
        # \throw Base.OperationFailed if the array is empty.
        # 
        def getFirstElement() -> StereoDescriptor: pass

        ##
        # \brief Returns the last element of the array.
        # 
        # \return The last element. 
        # 
        # \throw Base.OperationFailed if the array is empty.
        # 
        def getLastElement() -> StereoDescriptor: pass

        ##
        # \brief Returns the element at index <em>idx</em>.
        # 
        # The method is equivalent to \__getitem\__().
        # 
        # \param idx The zero-based index of the element.
        # 
        # \return The value of the element. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def getElement(idx: int) -> StereoDescriptor: pass

        ##
        # \brief Assigns a new value to the element at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the element.
        # \param value The new value of the element after assignment.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def setElement(idx: int, value: StereoDescriptor) -> None: pass

        ##
        # \brief Removes the element at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the element to remove.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def __delitem__(idx: int) -> None: pass

        ##
        # \brief Returns the element at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the element.
        # 
        # \return The value of the element. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def __getitem__(idx: int) -> StereoDescriptor: pass

        ##
        # \brief Returns the number of elements stored in the array.
        # 
        # \return The size of the array.
        # 
        def __len__() -> int: pass

        ##
        # \brief Assigns a new value to the element at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the element.
        # \param value The new value of the element after assignment.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, getSize()).
        # 
        def __setitem__(idx: int, value: StereoDescriptor) -> None: pass

        objectID = property(getObjectID)

        size = property(getSize)

    ##
    # \brief Contructs the \c StereoisomerGenerator instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Contructs a copy of the \c StereoisomerGenerator instance \a gen.
    # \param gen The \c StereoisomerGenerator instance to copy.
    # 
    def __init__(gen: StereoisomerGenerator) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c StereoisomerGenerator instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c StereoisomerGenerator instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Replaces the current state with a copy of the state of the \c StereoisomerGenerator instance \a gen.
    # \param gen The \c StereoisomerGenerator instance to copy.
    # \return \a self.
    # 
    def assign(gen: StereoisomerGenerator) -> StereoisomerGenerator: pass

    ##
    # \brief Sets the predicate used to filter atom stereocenters considered for enumeration.
    # 
    # \param pred The new atom predicate.
    # 
    def setAtomPredicate(pred: AtomPredicate) -> None: pass

    ##
    # \brief Returns the currently configured atom predicate.
    # 
    # \return The atom predicate.
    # 
    def getAtomPredicate() -> AtomPredicate: pass

    ##
    # \brief Sets the predicate used to filter bond stereocenters considered for enumeration.
    # 
    # \param pred The new bond predicate.
    # 
    def setBondPredicate(pred: BondPredicate) -> None: pass

    ##
    # \brief Returns the currently configured bond predicate.
    # 
    # \return The bond predicate.
    # 
    def getBondPredicate() -> BondPredicate: pass

    ##
    # \brief Specifies whether atom stereocenter configurations shall be enumerated.
    # 
    # \param enumerate If <tt>True</tt>, atom configurations will be enumerated.
    # 
    def enumerateAtomConfig(enumerate: bool) -> None: pass

    ##
    # \brief Tells whether atom stereocenter configurations are enumerated.
    # 
    # \return <tt>True</tt> if atom configurations are enumerated, and <tt>False</tt> otherwise.
    # 
    def atomConfigEnumerated() -> bool: pass

    ##
    # \brief Specifies whether bond stereocenter configurations shall be enumerated.
    # 
    # \param enumerate If <tt>True</tt>, bond configurations will be enumerated.
    # 
    def enumerateBondConfig(enumerate: bool) -> None: pass

    ##
    # \brief Tells whether bond stereocenter configurations are enumerated.
    # 
    # \return <tt>True</tt> if bond configurations are enumerated, and <tt>False</tt> otherwise.
    # 
    def bondConfigEnumerated() -> bool: pass

    ##
    # \brief Specifies whether stereocenters with already specified configurations shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, stereocenters with already specified configurations will be considered.
    # 
    def includeSpecifiedCenters(include: bool) -> None: pass

    ##
    # \brief Tells whether stereocenters with already specified configurations are considered for enumeration.
    # 
    # \return <tt>True</tt> if stereocenters with already specified configurations are considered , and <tt>False</tt> otherwise.
    # 
    def specifiedCentersIncluded() -> bool: pass

    ##
    # \brief Specifies whether topologically symmetric stereocenters shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, symmetric stereocenters will be considered.
    # 
    def includeSymmetricCenters(include: bool) -> None: pass

    ##
    # \brief Tells whether topologically symmetric stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if symmetric stereocenters are considered, and <tt>False</tt> otherwise.
    # 
    def symmetricCentersIncluded() -> bool: pass

    ##
    # \brief Specifies whether bridgehead atom stereocenters in fused ring systems shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, bridgehead atom stereocenters will be considered.
    # 
    def includeBridgeheadAtoms(include: bool) -> None: pass

    ##
    # \brief Tells whether bridgehead atom stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if bridgehead atom stereocenters are considered, and <tt>False</tt> otherwise.
    # 
    def bridgeheadAtomsIncluded() -> bool: pass

    ##
    # \brief Specifies whether invertible (pyramidal) nitrogen stereocenters shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, invertible nitrogens will be considered.
    # 
    def includeInvertibleNitrogens(include: bool) -> None: pass

    ##
    # \brief Tells whether invertible (pyramidal) nitrogen stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if invertible nitrogens are considered, and <tt>False</tt> otherwise.
    # 
    def invertibleNitrogensIncluded() -> bool: pass

    ##
    # \brief Specifies whether bond stereocenters in rings shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, bonds in rings of at least getMinRingSize() atoms will be considered.
    # 
    def includeRingBonds(include: bool) -> None: pass

    ##
    # \brief Tells whether ring bond stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if bonds in rings of at least getMinRingSize() atoms are considered, and <tt>False</tt> otherwise.
    # 
    def ringBondsIncluded() -> bool: pass

    ##
    # \brief Sets the minimum ring size for a ring bond to be eligible as a stereocenter.
    # 
    # \param min_size The new minimum ring size.
    # 
    def setMinRingSize(min_size: int) -> None: pass

    ##
    # \brief Returns the minimum ring size for a ring bond to be eligible as a stereocenter.
    # 
    # \return The minimum ring size.
    # 
    def getMinRingSize() -> int: pass

    ##
    # \brief Prepares the generator for enumerating the stereoisomers of the molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The input molecular graph.
    # 
    def setup(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Advances the enumeration by one step and updates the per-atom/per-bond stereo descriptor arrays.
    # 
    # \return <tt>True</tt> if a new stereoisomer was generated, and <tt>False</tt> if the enumeration is exhausted.
    # 
    def generate() -> bool: pass

    ##
    # \brief Returns the per-atom stereo descriptors for the current stereoisomer.
    # 
    # \return The atom stereo descriptor array.
    # 
    def getAtomDescriptors() -> StereoDescriptorArray: pass

    ##
    # \brief Returns the per-bond stereo descriptors for the current stereoisomer.
    # 
    # \return The bond stereo descriptor array.
    # 
    def getBondDescriptors() -> StereoDescriptorArray: pass

    objectID = property(getObjectID)

    atomPredicate = property(getAtomPredicate, setAtomPredicate)

    bondPredicate = property(getBondPredicate, setBondPredicate)

    enumAtomConfig = property(atomConfigEnumerated, enumerateAtomConfig)

    enumBondConfig = property(enumerateBondConfig, bondConfigEnumerated)

    incSpecifiedCenters = property(specifiedCentersIncluded, includeSpecifiedCenters)

    incSymmetricCenters = property(symmetricCentersIncluded, includeSymmetricCenters)

    incBridgeheadAtoms = property(bridgeheadAtomsIncluded, includeBridgeheadAtoms)

    incInvNitrogens = property(invertibleNitrogensIncluded, includeInvertibleNitrogens)

    incRingBonds = property(ringBondsIncluded, includeRingBonds)

    minRingSize = property(getMinRingSize, setMinRingSize)

    atomDescriptors = property(getAtomDescriptors)

    bondDescriptors = property(getBondDescriptors)
