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
# After calling setup() for an input molecular graph, each call to generate() yields the next stereoisomer (encoded as per-atom and per-bond StereoDescriptor arrays accessible via getAtomDescriptors() / getBondDescriptors()). generate() returns <tt>False</tt> when the enumeration is exhausted. Customizable atom and bond predicate functions plus several configurable constraints control which stereocenters are considered for enumeration.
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
        # \brief Returns the number of elements for which memory has been allocated.
        # 
        # The capacity is always greater than or equal to the number of currently stored elements.
        # 
        # \return The current capacity.
        # 
        def getCapacity() -> int: pass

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
    # \brief Sets the predicate function used to filter atom stereocenters considered for enumeration.
    # 
    # A predicate function overrides the restrictions enabled/disabled via includeSpecifiedCenters(bool), includeSymmetricCenters(bool), includeBridgeheadAtoms(bool) and includeInvertibleNitrogens(bool).
    # 
    # \param pred The new atom predicate.
    # 
    # \note By default, no predicate function is set.
    # 
    def setAtomPredicate(pred: AtomPredicate) -> None: pass

    ##
    # \brief Returns the currently configured atom predicate function.
    # 
    # \return The atom predicate function.
    # 
    def getAtomPredicate() -> AtomPredicate: pass

    ##
    # \brief Sets the predicate function used to filter bond stereocenters considered for enumeration.
    # 
    # A predicate function overrides the restrictions enabled/disabled via includeSpecifiedCenters(bool), includeSymmetricCenters(bool) and includeRingBonds(bool).
    # 
    # \param pred The new bond predicate function.
    # 
    # \note By default, no predicate function is set.
    # 
    def setBondPredicate(pred: BondPredicate) -> None: pass

    ##
    # \brief Returns the currently configured bond predicate function.
    # 
    # \return The bond predicate function.
    # 
    def getBondPredicate() -> BondPredicate: pass

    ##
    # \brief Specifies whether atom stereocenter configurations shall be enumerated.
    # 
    # \param enumerate If <tt>True</tt>, atom configurations will be enumerated.
    # 
    # \note The default setting is <tt>True</tt>.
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
    # \note The default setting is <tt>True</tt>.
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
    # \param include If <tt>True</tt>, already specified stereocenters will be considered.
    # 
    # \note The default setting is <tt>False</tt>.
    # 
    def includeSpecifiedCenters(include: bool) -> None: pass

    ##
    # \brief Tells whether stereocenters with already specified configurations are considered for enumeration.
    # 
    # \return <tt>True</tt> if already specified stereocenters are considered , and <tt>False</tt> otherwise.
    # 
    def specifiedCentersIncluded() -> bool: pass

    ##
    # \brief Specifies whether topologically symmetric stereocenters shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, symmetric stereocenters will be considered.
    # 
    # \note The default setting is <tt>False</tt>.
    # 
    def includeSymmetricCenters(include: bool) -> None: pass

    ##
    # \brief Tells whether topologically symmetric stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if symmetric stereocenters are considered, and <tt>False</tt> otherwise.
    # 
    def symmetricCentersIncluded() -> bool: pass

    ##
    # \brief Specifies whether fused ring system bridgehead atom stereocenters shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, bridgehead atom stereocenters will be considered.
    # 
    # \note The default setting is <tt>False</tt>.
    # 
    def includeBridgeheadAtoms(include: bool) -> None: pass

    ##
    # \brief Tells whether fused ring system bridgehead atom stereocenters are considered for enumeration.
    # 
    # \return <tt>True</tt> if bridgehead atom stereocenters are considered, and <tt>False</tt> otherwise.
    # 
    def bridgeheadAtomsIncluded() -> bool: pass

    ##
    # \brief Specifies whether invertible (pyramidal) nitrogen stereocenters shall be considered for enumeration.
    # 
    # \param include If <tt>True</tt>, invertible nitrogens will be considered.
    # 
    # \note The default setting is <tt>False</tt>.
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
    # \note The default setting is <tt>False</tt>.
    # 
    def includeRingBonds(include: bool) -> None: pass

    ##
    # \brief Tells whether bond stereocenters in rings are considered for enumeration.
    # 
    # \return <tt>True</tt> if bonds in rings of at least getMinRingSize() atoms are considered, and <tt>False</tt> otherwise.
    # 
    def ringBondsIncluded() -> bool: pass

    ##
    # \brief Sets the minimum ring size for a ring bond to be eligible as a stereocenter.
    # 
    # \param min_size The new minimum ring size.
    # 
    # \note The default minimum ring size is <em>8</em>.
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
