/* 
 * AutomorphismGroupSearch.hpp 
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
 * \brief Definition of class CDPL::Chem::AutomorphismGroupSearch.
 */

#ifndef CDPL_CHEM_AUTOMORPHISMGROUPSEARCH_HPP
#define CDPL_CHEM_AUTOMORPHISMGROUPSEARCH_HPP

#include <memory>
#include <functional>

#include "CDPL/Chem/APIPrefix.hpp"
#include "CDPL/Chem/SubstructureSearch.hpp"
#include "CDPL/Chem/AtomPropertyFlag.hpp"
#include "CDPL/Chem/BondPropertyFlag.hpp"
#include "CDPL/Chem/MatchExpression.hpp"


namespace CDPL
{

    namespace Chem
    {

        /**
         * \brief Enumerates the atom and bond self-mappings (automorphism group) of a molecular graph.
         *
         * The automorphism group of a molecular graph is the set of self-mappings (atom permutations and
         * the induced bond permutations) that preserve the molecular graph structure under the configured
         * atom and bond mapping constraints. %Atom and bond matching is configurable via bit masks composed by
         * a bitwise-OR combination of the constants defined in namespace Chem::AtomPropertyFlag
         * and Chem::BondPropertyFlag that are set using the methods setAtomPropertyFlags() and setBondPropertyFlags(), respectively.
         * Found mappings are recorded as Chem::AtomBondMapping instances that can be accessed via index through
         * the method getMapping() or iteration using the iterator pair returned by the methods begin() and end().
         * The method setFoundMappingCallback() allows to register a user-defined callback function that gets invoked
         * whenever a new mapping has been found.
         * The maximum number of stored solutions can be bounded by setMaxNumMappings() and stopSearch() allows an immediate
         * abort of the search process.
         * Furthermore, query &harr; target atom and bond mappings can be restricted to user-defined subsets by the methods
         * addAtomMappingConstraint() and addBondMappingConstraint(), respectively.
         */
        class CDPL_CHEM_API AutomorphismGroupSearch
        {
          public:
            /**
             * \brief Specifies the default set of atomic properties considered for atom matching.
             */
            static constexpr unsigned int DEF_ATOM_PROPERTY_FLAGS =
                AtomPropertyFlag::TYPE | AtomPropertyFlag::ISOTOPE |
                AtomPropertyFlag::H_COUNT | AtomPropertyFlag::FORMAL_CHARGE |
                AtomPropertyFlag::CONFIGURATION | AtomPropertyFlag::AROMATICITY |
                AtomPropertyFlag::EXPLICIT_BOND_COUNT | AtomPropertyFlag::HYBRIDIZATION_STATE;

            /**
             * \brief Specifies the default set of bond properties considered for bond matching.
             */
            static constexpr unsigned int DEF_BOND_PROPERTY_FLAGS =
                BondPropertyFlag::ORDER | BondPropertyFlag::TOPOLOGY |
                BondPropertyFlag::AROMATICITY | BondPropertyFlag::CONFIGURATION;

            /**
             * \brief A reference-counted smart pointer [\ref SHPTR] for dynamically allocated \c %AutomorphismGroupSearch instances.
             */
            typedef std::shared_ptr<AutomorphismGroupSearch> SharedPointer;

            /**
             * \brief A mutable random access iterator used to iterate over the stored Chem::AtomBondMapping instances.
             */
            typedef SubstructureSearch::MappingIterator MappingIterator;

            /**
             * \brief A constant random access iterator used to iterate over the stored \c const Chem::AtomBondMapping instances.
             */
            typedef SubstructureSearch::ConstMappingIterator ConstMappingIterator;

            /**
             * \brief Type of the callback function invoked for every found mapping.
             *
             * Returning \c false discards the mapping.
             */
            typedef std::function<bool(const MolecularGraph&, const AtomBondMapping&)> MappingCallbackFunction;

            /**
             * \brief Constructs and initializes the \c %AutomorphismGroupSearch instance for the specified atom and bond properties.
             * \param atom_flags Bitwise-OR combination of constants in namespace Chem::AtomPropertyFlag specifying the set of
             *                   considered atomic properties.
             * \param bond_flags Bitwise-OR combination of constants in namespace Chem::BondPropertyFlag specifying the set of
             *                   considered bond properties.
             */
            AutomorphismGroupSearch(unsigned int atom_flags = DEF_ATOM_PROPERTY_FLAGS,
                                    unsigned int bond_flags = DEF_BOND_PROPERTY_FLAGS);

            AutomorphismGroupSearch(const AutomorphismGroupSearch&) = delete;

            AutomorphismGroupSearch& operator=(const AutomorphismGroupSearch&) = delete;

            /**
             * \brief Specifies the atomic properties considered for atom matching during automorphism search.
             * \param flags Bitwise-OR combination of constants in namespace Chem::AtomPropertyFlag.
             */
            void setAtomPropertyFlags(unsigned int flags);

            /**
             * \brief Returns the atomic properties currently considered for atom matching.
             * \return The currently set bitwise-OR combination of constants in namespace Chem::AtomPropertyFlag.
             */
            unsigned int getAtomPropertyFlags() const;

            /**
             * \brief Specifies the bond properties considered for bond matching during automorphism search.
             * \param flags Bitwise-OR combination of constants in namespace Chem::BondPropertyFlag.
             */
            void setBondPropertyFlags(unsigned int flags);

            /**
             * \brief Returns the bond properties currently considered for bond matching.
             * \return The currently set bitwise-OR combination of constants in namespace Chem::BondPropertyFlag.
             */
            unsigned int getBondPropertyFlags() const;

            /**
             * \brief Specifies whether the identity mapping shall be included in the search results.
             * \param include If \c true, the identity mapping is also reported.
             */
            void includeIdentityMapping(bool include);

            /**
             * \brief Tells whether the identity mapping is included in the search results.
             * \return \c true if the identity mapping is included, and \c false otherwise.
             */
            bool identityMappingIncluded() const;

            /**
             * \brief Searches for the possible atom/bond mappings in the automorphism group of the molecular graph \a molgraph.
             *
             * The method will store all found mappings up to the maximum number of recorded mappings specified
             * by setMaxNumMappings(). 
             *
             * \param molgraph The molecular graph that has to be searched for automorphisms.
             * \return \c true if any mappings of the specified molecular graph have been found, and \c false
             *         otherwise.
             * \note Any atom/bond mappings that were recorded in a previous call to findMappings() will be
             *       discarded.
             */
            bool findMappings(const MolecularGraph& molgraph);

            /**
             * \brief Aborts a currently running findMappings() call.
             *
             * Intended to be invoked from within the callback installed via setFoundMappingCallback() to stop the
             * automorphism enumeration early.
             */
            void stopSearch();

            /**
             * \brief Returns the number of atom/bond mappings that were recorded in the last call to findMappings().
             * \return The number of atom/bond mappings that were recorded in the last call to findMappings().
             */
            std::size_t getNumMappings() const;

            /**
             * \brief Returns a non-\c const reference to the stored Chem::AtomBondMapping instance at index \a idx.
             * \param idx The zero-based index of the Chem::AtomBondMapping instance to return.
             * \return A non-\c const reference to the Chem::AtomBondMapping instance at index \a idx.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumMappings()).
             */
            AtomBondMapping& getMapping(std::size_t idx);

            /**
             * \brief Returns a \c const reference to the stored Chem::AtomBondMapping instance at index \a idx.
             * \param idx The zero-based index of the Chem::AtomBondMapping instance to return.
             * \return A \c const reference to the Chem::AtomBondMapping instance at index \a idx.
             * \throw Base::IndexError if \a idx is not in the range [0, getNumMappings()).
             */
            const AtomBondMapping& getMapping(std::size_t idx) const;

             /**
             * \brief Returns a mutable iterator pointing to the beginning of the stored Chem::AtomBondMapping instances.
             * \return A mutable iterator pointing to the beginning of the stored Chem::AtomBondMapping instances.
             */
            MappingIterator getMappingsBegin();

            /**
             * \brief Returns a constant iterator pointing to the beginning of the stored \c const Chem::AtomBondMapping instances.
             * \return A constant iterator pointing to the beginning of the stored \c const Chem::AtomBondMapping instances.
             */
            ConstMappingIterator getMappingsBegin() const;

            /**
             * \brief Returns a mutable iterator pointing to the end of the stored Chem::AtomBondMapping instances.
             * \return A mutable iterator pointing to the end of the stored Chem::AtomBondMapping instances.
             */
            MappingIterator getMappingsEnd();

            /**
             * \brief Returns a constant iterator pointing to the end of the stored \c const Chem::AtomBondMapping instances.
             * \return A constant iterator pointing to the end of the stored \c const Chem::AtomBondMapping instances.
             */
            ConstMappingIterator getMappingsEnd() const;

            /**
             * \brief Returns a mutable iterator pointing to the beginning of the stored Chem::AtomBondMapping instances.
             * \return A mutable iterator pointing to the beginning of the stored Chem::AtomBondMapping instances.
             */
            MappingIterator begin();

            /**
             * \brief Returns a constant iterator pointing to the beginning of the stored \c const Chem::AtomBondMapping instances.
             * \return A constant iterator pointing to the beginning of the stored \c const Chem::AtomBondMapping instances.
             */
            ConstMappingIterator begin() const;

            /**
             * \brief Returns a mutable iterator pointing to the end of the stored Chem::AtomBondMapping instances.
             * \return A mutable iterator pointing to the end of the stored Chem::AtomBondMapping instances.
             */
            MappingIterator end();

            /**
             * \brief Returns a constant iterator pointing to the end of the stored \c const Chem::AtomBondMapping instances.
             * \return A constant iterator pointing to the end of the stored \c const Chem::AtomBondMapping instances.
             */
            ConstMappingIterator end() const;

            /**
             * \brief Allows to specify a limit on the number of stored atom/bond mappings.
             *
             * In a call to findMappings() the automorphism search will terminate as soon as the specified maximum number of stored
             * atom/bond mappings has been reached. A previously set limit on the number of mappings can be disabled
             * by providing zero for the value of \a max_num_mappings.
             *
             * \param max_num_mappings The maximum number of atom/bond mappings to store.
             * \note By default, no limit is imposed on the number of stored mappings.
             */
            void setMaxNumMappings(std::size_t max_num_mappings);

            /**
             * \brief Returns the specified limit on the number of stored atom/bond mappings.
             * \return The specified maximum number of stored atom/bond mappings.
             * \see setMaxNumMappings(), findMappings() 
             */
            std::size_t getMaxNumMappings() const;

            /**
             * \brief Adds a constraint on the allowed atom mappings.
             *
             * By default, an atom can be mapped to any valid other atom. When this method gets
             * called for a particular atom pair (specified by \a atom1_idx and \a atom2_idx), a future 
             * search will report only those solutions which feature the specified mapping of the two atoms.
             * Multiple calls to addAtomMappingConstraint() for a particular atom enlarges the set of valid
             * mapping solutions.
             *
             * \param atom1_idx The index of the first atom.
             * \param atom2_idx The index of the second atom.
             */
            void addAtomMappingConstraint(std::size_t atom1_idx, std::size_t atom2_idx);

            /**
             * \brief Clears all previously defined atom mapping constraints.
             * \see addAtomMappingConstraint()
             */
            void clearAtomMappingConstraints();

            /**
             * \brief Adds a constraint on the allowed bond mappings.
             *
             * By default, an bond can be mapped to any valid other bond. When this method gets
             * called for a particular bond pair (specified by \a bond1_idx and \a bond2_idx), a future 
             * search will report only those solutions which feature the specified mapping of the two bonds.
             * Multiple calls to addBondMappingConstraint() for a particular bond enlarges the set of valid
             * mapping solutions.
             *
             * \param bond1_idx The index of the first bond.
             * \param bond2_idx The index of the second bond.
             */
            void addBondMappingConstraint(std::size_t bond1_idx, std::size_t bond2_idx);

            /**
             * \brief Clears all previously defined bond mapping constraints.
             * \see addBondMappingConstraint()
             */
            void clearBondMappingConstraints();
            
            /**
             * \brief Sets a callback function that is invoked for every atom/bond mapping found during findMappings().
             *
             * Returning \c false from the function discards the found mapping (will not be part of the search results).
             *
             * \param func The new callback function.
             */
            void setFoundMappingCallback(const MappingCallbackFunction& func);

            /**
             * \brief Returns the currently installed callback function invoked for every found atom/bond mapping.
             * \return A \c const reference to the installed callback function.
             */
            const MappingCallbackFunction& getFoundMappingCallback() const;

          private:
            const MatchExpression<Atom, MolecularGraph>::SharedPointer&
            getAtomMatchExpression(const Atom& atom) const;

            const MatchExpression<Bond, MolecularGraph>::SharedPointer&
            getBondMatchExpression(const Bond& bond) const;

            const MatchExpression<MolecularGraph>::SharedPointer&
            getMolGraphMatchExpression(const MolecularGraph& molgraph) const;

            class AtomMatchExpression : public MatchExpression<Atom, MolecularGraph>
            {

              public:
                AtomMatchExpression(AutomorphismGroupSearch* parent):
                    parent(parent) {}

                bool requiresAtomBondMapping() const;

                bool operator()(const Atom& query_atom, const MolecularGraph& query_molgraph,
                                const Atom& target_atom, const MolecularGraph& target_molgraph,
                                const Base::Any& aux_data) const;

                bool operator()(const Atom& query_atom, const MolecularGraph& query_molgraph,
                                const Atom& target_atom, const MolecularGraph& target_molgraph,
                                const AtomBondMapping& mapping, const Base::Any& aux_data) const;

              private:
                AutomorphismGroupSearch* parent;
                mutable unsigned int     type;
                mutable unsigned int     hybState;
                mutable std::size_t      isotope;
                mutable std::size_t      hCount;
                mutable long             charge;
                mutable bool             aromatic;
                mutable std::size_t      expBondCount;
            };

            class BondMatchExpression : public MatchExpression<Bond, MolecularGraph>
            {

              public:
                BondMatchExpression(AutomorphismGroupSearch* parent):
                    parent(parent) {}

                bool requiresAtomBondMapping() const;

                bool operator()(const Bond& query_bond, const MolecularGraph& query_molgraph,
                                const Bond& target_bond, const MolecularGraph& target_molgraph,
                                const Base::Any& aux_data) const;

                bool operator()(const Bond& query_bond, const MolecularGraph& query_molgraph,
                                const Bond& target_bond, const MolecularGraph& target_molgraph,
                                const AtomBondMapping& mapping, const Base::Any& aux_data) const;

              private:
                AutomorphismGroupSearch* parent;
                mutable std::size_t      order;
                mutable bool             inRing;
                mutable bool             aromatic;
            };

            class MolGraphMatchExpression : public MatchExpression<MolecularGraph>
            {

              public:
                MolGraphMatchExpression(const AutomorphismGroupSearch* parent):
                    parent(parent) {}

                bool requiresAtomBondMapping() const;

                bool operator()(const MolecularGraph& query_molgraph,
                                const MolecularGraph& target_molgraph,
                                const Base::Any&      aux_data) const;

                bool operator()(const MolecularGraph&  query_molgraph,
                                const MolecularGraph&  target_molgraph,
                                const AtomBondMapping& mapping, const Base::Any& aux_data) const;

              private:
                const AutomorphismGroupSearch* parent;
            };

            typedef MatchExpression<Atom, MolecularGraph>::SharedPointer AtomMatchExprPtr;
            typedef MatchExpression<Bond, MolecularGraph>::SharedPointer BondMatchExprPtr;
            typedef MatchExpression<MolecularGraph>::SharedPointer       MolGraphMatchExprPtr;

            SubstructureSearch      substructSearch;
            bool                    incIdentityMapping;
            unsigned int            atomPropFlags;
            unsigned int            bondPropFlags;
            AtomMatchExprPtr        atomMatchExpr;
            BondMatchExprPtr        bondMatchExpr;
            MolGraphMatchExprPtr    molGraphMatchExpr;
            MappingCallbackFunction mappingCallbackFunc;
            const Atom*             lastQueryAtom;
            const Bond*             lastQueryBond;
        };
    } // namespace Chem
} // namespace CDPL

#endif // CDPL_CHEM_AUTOMORPHISMGROUPSEARCH_HPP
