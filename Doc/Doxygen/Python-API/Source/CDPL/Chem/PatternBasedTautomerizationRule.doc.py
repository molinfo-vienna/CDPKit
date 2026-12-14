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
# \brief Substructure search pattern-based implementation of the Chem.TautomerizationRule interface.
# 
# The rule is configured with a set of transformation patterns describing the source substructure together with per-atom pair bond order changes that apply when the pattern matches plus optional exclude patterns (substructures that, when present, suppress the application of the rule). The setup() / generate() pair from the base class then enumerates the tautomers reachable from the parent molecular graph by applying the configured transformations.
# 
class PatternBasedTautomerizationRule(TautomerizationRule):

    ##
    # \brief Encodes an order change of the bond between two pattern atoms that gets applied when the parent transformation pattern matches.
    # 
    class BondOrderChange(Boost.Python.instance):

        ##
        # \brief Contructs the \c BondOrderChange instance.
        # 
        def __init__() -> None: pass

        ##
        # \brief Contructs a copy of the \c BondOrderChange instance \a bond_chg.
        # \param bond_chg The \c BondOrderChange instance to copy.
        # 
        def __init__(bond_chg: BondOrderChange) -> None: pass

        ##
        # \brief Replaces the current state with a copy of the state of the \c BondOrderChange instance \a bond_chg.
        # \param bond_chg The \c BondOrderChange instance to copy.
        # \return \a self.
        # 
        def assign(bond_chg: BondOrderChange) -> BondOrderChange: pass

        ##
        # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
        # 
        # Different Python \c BondOrderChange instances may reference the same underlying C++ class instance. The commonly used Python expression
        # <tt>a is not b</tt> thus cannot tell reliably whether the two \c BondOrderChange instances \e a and \e b reference different C++ objects. 
        # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
        # <tt>a.getObjectID() != b.getObjectID()</tt>.
        # 
        # \return The numeric ID of the internally referenced C++ class instance.
        # 
        def getObjectID() -> int: pass

        ##
        # \brief Returns the pattern atom mapping identifier of the first atom of the bond whose order changes.
        # \return The pattern atom mapping identifier of the first atom of the bond.
        # 
        def getAtom1ID() -> int: pass

        ##
        # \brief Sets the pattern atom mapping identifier of the first atom of the bond whose order changes.
        # \param id The pattern atom mapping identifier of the first atom of the bond.
        # 
        def setAtom1ID(id: int) -> None: pass

        ##
        # \brief Returns the pattern atom mapping identifier of the second atom of the bond whose order changes.
        # \return The pattern atom mapping identifier of the second atom of the bond.
        # 
        def getAtom2ID() -> int: pass

        ##
        # \brief Sets the pattern atom mapping identifier of the second atom of the bond whose order changes.
        # \param id The pattern atom mapping identifier of the second atom of the bond.
        # 
        def setAtom2ID(id: int) -> None: pass

        ##
        # \brief Returns the bond order delta applied to the matched bond.
        # \return The bond order delta applied to the matched bond (positive = increase, negative = decrease).
        # 
        def getOrderChange() -> int: pass

        ##
        # \brief Sets the bond order delta to apply to the matched bond.
        # \param value The bond order delta to apply to the matched bond (positive = increase, negative = decrease).
        # 
        def setOrderChange(value: int) -> None: pass

        objectID = property(getObjectID)

        atom1ID = property(getAtom1ID)

        atom2ID = property(getAtom2ID)

        orderChange = property(getOrderChange)

    ##
    # \brief Constructs the <tt>PatternBasedTautomerizationRule</tt> instance with the given rule identifier.
    # 
    # \param rule_id The rule identifier
    # 
    # \see getID()
    # 
    def __init__(rule_id: int) -> None: pass

    ##
    # \brief Constructs a <tt>PatternBasedTautomerizationRule</tt> instance that is copy of <em>rule</em>.
    # 
    # \param rule The other rule to copy.
    # 
    def __init__(rule: PatternBasedTautomerizationRule) -> None: pass

    ##
    # \brief Registers a new transformation pattern.
    # 
    # %Bond order changes are read from the sequence \a bond_chgs.
    # Each element must be a value of type BondOrderChange that specifies the bond to change
    # via the mapping identifiers of the match pattern atoms.
    # 
    # \param molgraph The match pattern specifying the substructure to transform.
    # \param bond_chgs A sequence of BondOrderChange objects.
    # 
    def addTransformationPattern(molgraph: MolecularGraph, bond_chgs: object) -> None: pass

    ##
    # \brief Registers a rule exclude pattern.
    # 
    # %Any matching substructures present in the parent molecular graph will be excluded from structure transformations.
    # 
    # \param molgraph The exclude match pattern.
    # 
    def addExcludePattern(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Appends all registered search patterns of <em>rule</em> to the exclude pattern list of this rule.
    # 
    # \param rule The source rule whose search patterns shall be added.
    # 
    def addExcludePatterns(rule: PatternBasedTautomerizationRule) -> None: pass

    ##
    # \brief Removes all registered exclude patterns.
    # 
    def clearExcludePatterns() -> None: pass

    ##
    # \brief Replaces the state of this rule by a copy of the state of <em>rule</em>.
    # 
    # \param rule The other rule to copy.
    # 
    # \return \a self.
    # 
    def assign(rule: PatternBasedTautomerizationRule) -> PatternBasedTautomerizationRule: pass
