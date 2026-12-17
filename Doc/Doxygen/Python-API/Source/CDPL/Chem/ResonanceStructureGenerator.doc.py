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
# \brief Enumerates the resonance structures of a molecular graph by redistributing &pi;-electrons across conjugated bonds.
# 
# For each generated resonance structure the formal atom charges and bond orders are reported as a ResonanceStructure data record. Optional postprocessing minimizes octet rule violations, sp-hybridization geometry violations, and 1,2-charge separations on adjacent carbon atoms.
# 
class ResonanceStructureGenerator(Boost.Python.instance):

    ##
    # \brief Data structure storing formal atom charges and bond orders that define a single resonance structure.
    # 
    class ResonanceStructure(Boost.Python.instance):

        ##
        # \brief Contructs a copy of the \c ResonanceStructure instance \a res_struct.
        # \param res_struct The \c ResonanceStructure instance to copy.
        # 
        def __init__(res_struct: ResonanceStructure) -> None: pass

        ##
        # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
        # 
        # Different Python \c ResonanceStructure instances may reference the same underlying C++ class instance. The commonly used Python expression
        # <tt>a is not b</tt> thus cannot tell reliably whether the two \c ResonanceStructure instances \e a and \e b reference different C++ objects. 
        # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
        # <tt>a.getObjectID() != b.getObjectID()</tt>.
        # 
        # \return The numeric ID of the internally referenced C++ class instance.
        # 
        def getObjectID() -> int: pass

        ##
        # \brief Replaces the current state with a copy of the state of the \c ResonanceStructure instance \a res_struct.
        # \param res_struct The \c ResonanceStructure instance to copy.
        # \return \a self.
        # 
        def assign(res_struct: ResonanceStructure) -> ResonanceStructure: pass

        ##
        # \brief Returns the formal atom charges of this resonance structure.
        # 
        # \return The formal charge array.
        # 
        def getAtomCharges() -> Util.LArray: pass

        ##
        # \brief Returns the bond orders of this resonance structure.
        # 
        # \return The bond order array.
        # 
        def getBondOrders() -> Util.STArray: pass

        objectID = property(getObjectID)

        atomCharges = property(getAtomCharges)

        bondOrders = property(getBondOrders)

    ##
    # \brief Constructs the <tt>ResonanceStructureGenerator</tt> instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Constructs a copy of the <tt>ResonanceStructureGenerator</tt> instance <em>gen</em>.
    # 
    # \param gen The generator to copy.
    # 
    def __init__(gen: ResonanceStructureGenerator) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c ResonanceStructureGenerator instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c ResonanceStructureGenerator instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Replaces the state of this generator by a copy of the state of <em>gen</em>.
    # 
    # \param gen The generator to copy.
    # 
    # \return \a self.
    # 
    def assign(gen: ResonanceStructureGenerator) -> ResonanceStructureGenerator: pass

    ##
    # \brief Tells whether only resonance structures with a minimum number of octet rule violations are output.
    # 
    # \return <tt>True</tt> if octet rule violations by atoms of the configured types are kept to a minimum.
    # 
    def octetRuleViolationsMinimized() -> bool: pass

    ##
    # \brief Specifies whether only resonance structures with a minimum number of octet rule violations shall be output.
    # 
    # \param minimize If <tt>True</tt>, octet rule violations by atoms of the configured types will be kept to a minimum.
    # 
    def minimizeOctetRuleViolations(minimize: bool) -> None: pass

    ##
    # \brief Tells whether only resonance structures with a minimum number of sp-hybridization geometry violations are output.
    # 
    # \return <tt>True</tt> if sp-hybridization geometry violations are kept to a minimum.
    # 
    def sp1GeometryViolationsMinimized() -> bool: pass

    ##
    # \brief Specifies whether only resonance structures with a minimum number of sp-hybridization geometry violations shall be output.
    # 
    # \param minimize If <tt>True</tt>, sp-hybridization geometry violations will be kept to a minimum.
    # 
    def minimizeSP1GeometryViolations(minimize: bool) -> None: pass

    ##
    # \brief Tells whether only resonance structures with a minimum number of 1,2-charge separations on adjacent carbon atoms are output.
    # 
    # \return <tt>True</tt> if 1,2-charged carbon-carbon bonds are kept to a minimum.
    # 
    def carbonBond12ChargesMinimized() -> bool: pass

    ##
    # \brief Specifies whether only resonance structures with a minimum number of 1,2-charge separations on adjacent carbon atoms shall be output.
    # 
    # \param minimize If <tt>True</tt>, 1,2-charged carbon-carbon bonds will be kept to a minimum.
    # 
    def minimizeCarbonBond12Charges(minimize: bool) -> None: pass

    ##
    # \brief Returns the bit mask of atom types considered for octet rule violation checking.
    # 
    # \return The bit mask (indexed by Chem.AtomType value).
    # 
    def getOctetRuleCheckAtomTypes() -> Util.BitSet: pass

    ##
    # \brief Returns the configured maximum allowed difference between the lowest and highest total absolute formal atom charge count of output resonance structures.
    # 
    # \return The total absolute formal atom charge count window size.
    # 
    def getChargeCountWindow() -> int: pass

    ##
    # \brief Sets the maximum allowed difference between the lowest and highest total absolute formal atom charge count of output resonance structures.
    # 
    # \param win_size The total absolute formal atom charge count window size.
    # 
    def setChargeCountWindow(win_size: int) -> None: pass

    ##
    # \brief Returns the upper limit on the number of resonance structures generated per molecular graph.
    # 
    # \return The output structure limit.
    # 
    def getMaxNumGeneratedStructures() -> int: pass

    ##
    # \brief Sets the upper limit on the number of resonance structures generated per molecular graph.
    # 
    # \param max_num The new output structure limit.
    # 
    def setMaxNumGeneratedStructures(max_num: int) -> None: pass

    ##
    # \brief Generates all unique resonance structures of the molecular graph <em>molgraph</em> according to the configured constraints.
    # 
    # \param molgraph The molecular graph for which to generate the resonance structures.
    # 
    def generate(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the number of generated resonance structures.
    # 
    # \return The number of generated resonance structures.
    # 
    def getNumStructures() -> int: pass

    ##
    # \brief Returns the resonance structure data record at index <em>idx</em>.
    # 
    # \param idx The zero-based resonance structure data record index.
    # 
    # \return The resonance structure data record. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumStructures()).
    # 
    def getResonanceStructure(idx: int) -> ResonanceStructure: pass

    ##
    # \brief Returns the resonance structure data record at index <em>idx</em>.
    # 
    # \param idx The zero-based resonance structure data record index.
    # 
    # \return The resonance structure data record. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumStructures()).
    # 
    def __getitem__(idx: int) -> ResonanceStructure: pass

    ##
    # \brief Returns the number of generated resonance structures.
    # 
    # \return The number of generated resonance structures.
    # 
    def __len__() -> int: pass

    objectID = property(getObjectID)

    numStructures = property(getNumStructures)

    minOctetRuleViolations = property(octetRuleViolationsMinimized, minimizeOctetRuleViolations)

    minSP1GeometryViolations = property(sp1GeometryViolationsMinimized, minimizeSP1GeometryViolations)

    minCarbonBond12Charges = property(carbonBond12ChargesMinimized, minimizeCarbonBond12Charges)

    octetRuleCheckAtomTypes = property(getOctetRuleCheckAtomTypes)

    chargeCountWindow = property(getChargeCountWindow, setChargeCountWindow)

    maxNumGeneratedStructures = property(getMaxNumGeneratedStructures, setMaxNumGeneratedStructures)
