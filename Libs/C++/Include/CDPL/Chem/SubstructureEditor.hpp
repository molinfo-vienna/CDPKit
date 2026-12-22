/* 
 * SubstructureEditor.hpp 
 *
 * This file is part of the Chemical Data Processing Toolkit
 *
 * Copyright (C) 2003 Thomas Seidel <thomas.seidel@univie.ac.at>
 *
 * This library is free software; you can redistribute it and/or
 * modify it under the terms of the GNU Lesser General Public
 * License as published by the Free Software Foundation; either
 * version 2 of the License, or (at your option) any later version.
 *
 * This library is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
 * Lesser General Public License for more details.
 *
 * You should have received a copy of the GNU Lesser General Public License
 * along with this library; see the file COPYING. If not, write to
 * the Free Software Foundation, Inc., 59 Temple Place - Suite 330,
 * Boston, MA 02111-1307, USA.
 */

/**
 * \file
 * \brief Definition of class CDPL::Chem::SubstructureEditor.
 */

#ifndef CDPL_CHEM_SUBSTRUCTUREEDITOR_HPP
#define CDPL_CHEM_SUBSTRUCTUREEDITOR_HPP

#include <cstddef>
#include <vector>
#include <memory>
#include <unordered_set>

#include <boost/iterator/transform_iterator.hpp>

#include "CDPL/Chem/APIPrefix.hpp"
#include "CDPL/Chem/MolecularGraph.hpp"
#include "CDPL/Chem/SubstructureSearch.hpp"
#include "CDPL/Util/BitSet.hpp"
#include "CDPL/Util/ObjectStack.hpp"


namespace CDPL
{

    namespace Chem
    {

        class Molecule;
        class StereoDescriptor;

        /**
         * \brief Pattern-driven editor that rewrites matched substructures of a molecule according to a given editing template.
         *
         * Search patterns supply the substructures the editor will look for. The (single) result pattern
         * defines what each match is rewritten to and exclude patterns mark matches that must be skipped (a
         * search match is discarded when its atoms/bonds form a subset of any exclude match). The editor
         * iterates until no further matches can be transformed and returns the number of applied edits.
         *
         * In the substructure search pattern(s), any atoms to be edited and/or atoms connected by bonds to be modified must be labeled
         * by a unique non-zero integer number (via function Chem::setAtomMappingID()).
         * These numeric identifiers are used to establish an unambiguous mapping between the atoms/bonds of the search pattern
         * and the result pattern encoding the editing instructions.
         *
         * Editing result patterns have to be composed according to the following rules:
         * - Atoms of the molecule matching labeled search pattern atoms are referenced by their numeric identifier (likewise specified via Chem::setAtomMappingID())
         * - A bond between two labeled atoms in the result pattern will be mapped to the bond of the molecule that matched the corresponding bond of the search pattern
         * - If such a bond of the molecule does not exist it will be created with the specified bond order, 2D stereo flag and configuration
         * - A molecule bond connecting two atoms that match labeled search pattern atoms which is not occurring in the result pattern will be left unchanged
         * - A molecule atom matching a labeled search pattern atom which is not occurring in the result pattern will be left unchanged
         * - A labeled atom in the result pattern with a numeric identifier that does not occur in the search pattern will be created with specified
         *   properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...)
         * - Any unlabeled atoms in the result pattern will be created with the specified properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...)
         * - Bonds to/between unlabeled result pattern atoms will be created with the specified bond order, 2D stereo flag and configuration
         * - For a mapped molecule atom only those properties (name, type, symbol, form. charge, isotope, chirality, rad. type, rad. elec. count, ...) that were specified for the corresponding result
         *   pattern atom will be modified
         * - For a mapped molecule bond only those properties (order, 2D stereo flag and configuration) that were specified for the corresponding result
         *   pattern bond will be modified
         * - If the value of the pattern atom type property (see Chem::setType()) is \e 0 then the mapped molecule atom including any incident bonds will be removed
         * - If the value of the pattern bond order property (see Chem::setOrder()) is \e 0 then the mapped molecule bond will be removed
         *
         * \since 1.3.0
         */
        class CDPL_CHEM_API SubstructureEditor
        {

            struct Pattern;

            typedef std::vector<Pattern> PatternList;
            typedef const MolecularGraph::SharedPointer& (*GetMolGraphFunc)(const Pattern&);

          public:
            /**
             * \brief A reference-counted smart pointer [\ref SHPTR] for dynamically allocated \c %SubstructureEditor instances.
             */
            typedef std::shared_ptr<SubstructureEditor> SharedPointer;

            /**
             * \brief A constant iterator used to iterate over the stored search/exclude pattern Chem::MolecularGraph instances.
             */
            typedef boost::transform_iterator<GetMolGraphFunc, PatternList::const_iterator> ConstPatternIterator;

            /**
             * \brief A mutable iterator used to iterate over the stored search/exclude pattern Chem::MolecularGraph instances.
             */
            typedef boost::transform_iterator<GetMolGraphFunc, PatternList::iterator>       PatternIterator;

            /**
             * \brief Constructs the \c %SubstructureEditor instance.
             */
            SubstructureEditor();

            /**
             * \brief Constructs a copy of the \c %SubstructureEditor instance \a editor.
             * \param editor The other editor instance to copy.
             */
            SubstructureEditor(const SubstructureEditor& editor);

            /**
             * \brief Destructor.
             *
             * Destroys the \c %SubstructureEditor instance and frees all allocated resources.
             */
            ~SubstructureEditor();

            /**
             * \brief Appends a new substructure search pattern to the current set of patterns.
             * \param molgraph The molecular graph of the substructure search pattern to add.
             */
            void addSearchPattern(const MolecularGraph::SharedPointer& molgraph);

            /**
             * \brief Returns the number of stored substructure search patterns.
             * \return The number of stored search patterns.
             */
            std::size_t getNumSearchPatterns() const;

            /**
             * \brief Returns the molecular graph of the substructure search pattern at index \a idx.
             * \param idx The zero-based search pattern index.
             * \return A shared pointer to the molecular graph of the search pattern at index \a idx.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumSearchPatterns()).
             */
            const MolecularGraph::SharedPointer& getSearchPattern(std::size_t idx) const;

            /**
             * \brief Removes the substructure search pattern at index \a idx.
             * \param idx The zero-based search pattern index.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumSearchPatterns()).
             */
            void removeSearchPattern(std::size_t idx);

            /**
             * \brief Removes the substructure search pattern pointed to by \a it.
             * \param it An iterator pointing to the search pattern.
             * \throw Base::RangeError if \a it is not in the range [getSearchPatternsBegin(), getSearchPatternsEnd()).
             */
            void removeSearchPattern(const PatternIterator& it);

            /**
             * \brief Clears the current set of substructure search patterns.
             */
            void clearSearchPatterns();

            /**
             * \brief Returns a mutable iterator pointing to the beginning of the stored search pattern Chem::MolecularGraph instances.
             * \return A mutable iterator pointing to the beginning of the stored search pattern Chem::MolecularGraph instances.
             */
            PatternIterator getSearchPatternsBegin();

            /**
             * \brief Returns a mutable iterator pointing to the end of the stored search pattern Chem::MolecularGraph instances.
             * \return A mutable iterator pointing to the end of the stored search pattern Chem::MolecularGraph instances.
             */
            PatternIterator getSearchPatternsEnd();

            /**
             * \brief Returns a constant iterator pointing to the beginning of the stored search pattern \c const Chem::MolecularGraph instances.
             * \return A constant iterator pointing to the beginning of the stored search pattern \c const Chem::MolecularGraph instances.
             */
            ConstPatternIterator getSearchPatternsBegin() const;

            /**
             * \brief Returns a constant iterator pointing to the end of the stored search pattern \c const Chem::MolecularGraph instances.
             * \return A constant iterator pointing to the end of the stored search pattern \c const Chem::MolecularGraph instances.
             */
            ConstPatternIterator getSearchPatternsEnd() const;

            /**
             * \brief Appends a new substructure exclude pattern to the current set of patterns.
             * \param molgraph The molecular graph of the substructure exclude pattern to add.
             */
            void addExcludePattern(const MolecularGraph::SharedPointer& molgraph);

            /**
             * \brief Returns the number of stored substructure exclude patterns.
             * \return The number of stored exclude patterns.
             */
            std::size_t getNumExcludePatterns() const;

            /**
             * \brief Returns the molecular graph of the substructure exclude pattern at index \a idx.
             * \param idx The zero-based exclude pattern index.
             * \return A shared pointer to the molecular graph of the exclude pattern at index \a idx.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumExcludePatterns()).
             */
            const MolecularGraph::SharedPointer& getExcludePattern(std::size_t idx) const;

            /**
             * \brief Removes the substructure exclude pattern at index \a idx.
             * \param idx The zero-based exclude pattern index.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumExcludePatterns()).
             */
            void removeExcludePattern(std::size_t idx);

            /**
             * \brief Removes the substructure exclude pattern pointed to by \a it.
             * \param it An iterator pointing to the exclude pattern.
             * \throw Base::RangeError if \a it is not in the range [getExcludePatternsBegin(), getExcludePatternsEnd()).
             */
            void removeExcludePattern(const PatternIterator& it);

            /**
             * \brief Clears the current set of substructure exclude patterns.
             */
            void clearExcludePatterns();

            /**
             * \brief Returns a mutable iterator pointing to the beginning of the stored exclude pattern Chem::MolecularGraph instances.
             * \return A mutable iterator pointing to the beginning of the stored exclude pattern Chem::MolecularGraph instances.
             */
            PatternIterator getExcludePatternsBegin();

            /**
             * \brief Returns a mutable iterator pointing to the end of the stored exclude pattern Chem::MolecularGraph instances.
             * \return A mutable iterator pointing to the end of the stored exclude pattern Chem::MolecularGraph instances.
             */
            PatternIterator getExcludePatternsEnd();

            /**
             * \brief Returns a constant iterator pointing to the beginning of the stored exclude pattern \c const Chem::MolecularGraph instances.
             * \return A constant iterator pointing to the beginning of the stored exclude pattern \c const Chem::MolecularGraph instances.
             */
            ConstPatternIterator getExcludePatternsBegin() const;

            /**
             * \brief Returns a constant iterator pointing to the end of the stored exclude pattern \c const Chem::MolecularGraph instances.
             * \return A constant iterator pointing to the end of the stored exclude pattern \c const Chem::MolecularGraph instances.
             */
            ConstPatternIterator getExcludePatternsEnd() const;

            /**
             * \brief Sets the result pattern that defines how matching molecule substructures will be rewritten.
             * \param molgraph The molecular graph of the result pattern.
             */
            void setResultPattern(const MolecularGraph::SharedPointer& molgraph);

            /**
             * \brief Returns the currently set result pattern.
             * \return A shared pointer to the molecular graph of the currently set result pattern, or a null pointer if none has been set.
             */
            const MolecularGraph::SharedPointer& getResultPattern() const;

            /**
             * \brief Clears the current editing result pattern and the sets of substructure search and exclude patterns.
             */
            void clear();

            /**
             * \brief Edits the molecule \a mol in place by applying the result pattern at every search pattern match
             *        that is not covered by an exclude pattern.
             * \param mol The molecule to edit.
             * \return The number of applied transformations.
             */
            std::size_t edit(Molecule& mol);

            /**
             * \brief Copies the molecular graph \a molgraph into the molecule \a res_mol and then edits it by calling edit(Molecule&).
             * \param molgraph The source molecular graph.
             * \param res_mol The molecule receiving the edited result.
             * \return The number of applied transformations.
             */
            std::size_t edit(const MolecularGraph& molgraph, Molecule& res_mol);

            /**
             * \brief Copies the state of the \c %SubstructureEditor instance \a gen.
             * \param gen The other editor instance to copy.
             * \return A reference to itself.
             */
            SubstructureEditor& operator=(const SubstructureEditor& gen);

          private:
            struct Pattern
            {

                Pattern(const MolecularGraph::SharedPointer& molgraph):
                    molGraph(molgraph), subSearch(new Chem::SubstructureSearch(*molgraph))
                    {}

                MolecularGraph::SharedPointer     molGraph;
                SubstructureSearch::SharedPointer subSearch;
            };

            bool edit(Molecule& mol, const AtomMapping& mapping);

            bool editAtomStereoDescriptors(Molecule& mol) const;
            bool editBondStereoDescriptors(Molecule& mol) const;

            void getExcludeMatches(const MolecularGraph& molgraph);

            bool createMatchedAtomAndBondMask(const MolecularGraph& molgraph, const AtomBondMapping& mapping,
                                              Util::BitSet& mask, bool lbld_only, bool init) const;

            Chem::Atom* getMappedAtomForID(const AtomMapping& mapping, std::size_t id) const;
            const Chem::Atom* getNeighbor(const Atom* ctr_atom, const Atom* excl_nbr) const;

            template <typename T>
            void copyProperty(const T& src_cntnr, T& tgt_cntnr, const Base::LookupKey& key) const;

            template <typename VT, typename T>
            bool copyPropertyWithChangeCheck(const T& src_cntnr, T& tgt_cntnr, const Base::LookupKey& key) const;

            bool setStereoDescriptorWithChangeCheck(Atom& atom, const StereoDescriptor& descr) const;
            bool setStereoDescriptorWithChangeCheck(Bond& bond, const StereoDescriptor& descr) const;

            static const MolecularGraph::SharedPointer& getMolGraph(const Pattern& ptn);

            typedef Util::ObjectStack<Util::BitSet> BitSetCache;
            typedef std::vector<Util::BitSet*>      BitSetList;
            typedef std::vector<Atom*>              AtomArray;
            typedef std::unordered_set<Atom*>       AtomSet;
            typedef std::unordered_set<Bond*>       BondSet;

            PatternList                   searchPatterns;
            PatternList                   excludePatterns;
            MolecularGraph::SharedPointer resultPattern;
            BitSetList                    excludeMatches;
            AtomArray                     resPtnAtomMapping;
            AtomSet                       hybStateUpdateAtoms;
            AtomSet                       configUpdateAtoms;
            BondSet                       configUpdateBonds;
            BitSetCache                   bitSetCache;
        };
    } // namespace Chem
} // namespace CDPL

#endif // CDPL_CHEM_SUBSTRUCTUREEDITOR_HPP
