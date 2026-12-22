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
# \brief Pattern-driven editor that rewrites matched substructures of a molecule according to a given editing template.
# 
# Search patterns supply the substructures the editor will look for. The (single) result pattern defines what each match is rewritten to and exclude patterns mark matches that must be skipped (a search match is discarded when its atoms/bonds form a subset of any exclude match). The editor iterates until no further matches can be transformed and returns the number of applied edits.
# 
# In the substructure search pattern(s), any atoms to be edited and/or atoms connected by bonds to be modified must be labeled by a unique non-zero integer number (via function Chem.setAtomMappingID()). These numeric identifiers are used to establish an unambiguous mapping between the atoms/bonds of the search pattern and the result pattern encoding the editing instructions.
# 
# Editing result patterns have to be composed according to the following rules:
#  - Atoms of the molecule matching labeled search pattern atoms are referenced by their numeric identifier (likewise specified via Chem.setAtomMappingID())
#  - A bond between two labeled atoms in the result pattern will be mapped to the bond of the molecule that matched the corresponding bond of the search pattern
#  - If such a bond of the molecule does not exist it will be created with the specified bond order, 2D stereo flag and configuration
#  - A molecule bond connecting two atoms that match labeled search pattern atoms which is not occurring in the result pattern will be left unchanged
#  - A molecule atom matching a labeled search pattern atom which is not occurring in the result pattern will be left unchanged
#  - A labeled atom in the result pattern with a numeric identifier that does not occur in the search pattern will be created with specified properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...)
#  - %Any unlabeled atoms in the result pattern will be created with the specified properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...)
#  - Bonds to/between unlabeled result pattern atoms will be created with the specified bond order, 2D stereo flag and configuration
#  - For a mapped molecule atom only those properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...) that were specified for the corresponding result pattern atom will be modified
#  - For a mapped molecule bond only those properties (order, 2D stereo flag and configuration) that were specified for the corresponding result pattern bond will be modified
#  - If the value of the pattern atom type property (see Chem.setType()) is <em>0</em> then the mapped molecule atom including any incident bonds will be removed
#  - If the value of the pattern bond order property (see Chem.setOrder()) is <em>0</em> then the mapped molecule bond will be removed
# 
# \since 1.3.0
# 
class SubstructureEditor(Boost.Python.instance):

    ##
    # \brief Constructs the <tt>SubstructureEditor</tt> instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Constructs a copy of the <tt>SubstructureEditor</tt> instance <em>editor</em>.
    # 
    # \param editor The other editor instance to copy.
    # 
    def __init__(editor: SubstructureEditor) -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c SubstructureEditor instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c SubstructureEditor instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Replaces the current state with a copy of the state of the \c SubstructureEditor instance \a editor.
    # \param editor The \c SubstructureEditor instance to copy.
    # \return \a self.
    # 
    def assign(editor: SubstructureEditor) -> SubstructureEditor: pass

    ##
    # \brief Appends a new substructure search pattern to the current set of patterns.
    # 
    # \param molgraph The molecular graph of the substructure search pattern to add.
    # 
    def addSearchPattern(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the number of stored substructure search patterns.
    # 
    # \return The number of stored search patterns.
    # 
    def getNumSearchPatterns() -> int: pass

    ##
    # \brief Returns the molecular graph of the substructure search pattern at index <em>idx</em>.
    # 
    # \param idx The zero-based search pattern index.
    # 
    # \return The molecular graph of the search pattern at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumSearchPatterns()).
    # 
    def getSearchPattern(idx: int) -> MolecularGraph: pass

    ##
    # \brief Removes the substructure search pattern at index <em>idx</em>.
    # 
    # \param idx The zero-based search pattern index.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumSearchPatterns()).
    # 
    def removeSearchPattern(idx: int) -> None: pass

    ##
    # \brief Clears the current set of substructure search patterns.
    # 
    def clearSearchPatterns() -> None: pass

    ##
    # \brief Appends a new substructure exclude pattern to the current set of patterns.
    # 
    # \param molgraph The molecular graph of the substructure exclude pattern to add.
    # 
    def addExcludePattern(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the number of stored substructure exclude patterns.
    # 
    # \return The number of stored exclude patterns.
    # 
    def getNumExcludePatterns() -> int: pass

    ##
    # \brief Returns the molecular graph of the substructure exclude pattern at index <em>idx</em>.
    # 
    # \param idx The zero-based exclude pattern index.
    # 
    # \return The molecular graph of the exclude pattern at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumExcludePatterns()).
    # 
    def getExcludePattern(idx: int) -> MolecularGraph: pass

    ##
    # \brief Removes the substructure exclude pattern at index <em>idx</em>.
    # 
    # \param idx The zero-based exclude pattern index.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumExcludePatterns()).
    # 
    def removeExcludePattern(idx: int) -> None: pass

    ##
    # \brief Clears the current set of substructure exclude patterns.
    # 
    def clearExcludePatterns() -> None: pass

    ##
    # \brief Sets the result pattern that defines how matching molecule substructures will be rewritten.
    # 
    # \param molgraph The molecular graph of the result pattern.
    # 
    def setResultPattern(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the currently set result pattern.
    # 
    # \return The molecular graph of the currently set result pattern or \c None if not specified.
    # 
    def getResultPattern() -> MolecularGraph: pass

    ##
    # \brief Clears the current editing result pattern and the sets of substructure search and exclude patterns.
    # 
    def clear() -> None: pass

    ##
    # \brief Edits the molecule <em>mol</em> in place by applying the result pattern at every search pattern match that is not covered by an exclude pattern.
    # 
    # \param mol The molecule to edit.
    # 
    # \return The number of applied transformations.
    # 
    def edit(mol: Molecule) -> int: pass

    ##
    # \brief Copies the molecular graph <em>molgraph</em> into the molecule <em>res_mol</em> and then edits it by calling edit(Molecule).
    # 
    # \param molgraph The source molecular graph.
    # \param res_mol The molecule receiving the edited result.
    # 
    # \return The number of applied transformations.
    # 
    def edit(molgraph: MolecularGraph, res_mol: Molecule) -> int: pass

    objectID = property(getObjectID)

    numSearchPatterns = property(getNumSearchPatterns)

    numExcludePatterns = property(getNumExcludePatterns)

    resultPattern = property(getResultPattern, setResultPattern)
