/* 
 * GenericHydrogen15ShiftTautomerization.hpp 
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
 * \brief Definition of class CDPL::Chem::GenericHydrogen15ShiftTautomerization.
 */

#ifndef CDPL_CHEM_GENERICHYDROGEN15SHIFTTAUTOMERIZATION_HPP
#define CDPL_CHEM_GENERICHYDROGEN15SHIFTTAUTOMERIZATION_HPP

#include "CDPL/Chem/APIPrefix.hpp"
#include "CDPL/Chem/PatternBasedTautomerizationRule.hpp"


namespace CDPL
{

    namespace Chem
    {

        /**
         * \brief Chem::TautomerizationRule implementation for the generation of tautomeric forms that result from
         *        proton migration between susceptible atoms separated by four bonds.
         */
        class CDPL_CHEM_API GenericHydrogen15ShiftTautomerization : public PatternBasedTautomerizationRule
        {

          public:
            /**
             * \brief Constructs the rule and registers the corresponding 1,5-H-shift transformation patterns.
             *
             * Numeric rule identifier: Chem::TautomerizationType::GENERIC_H_15_SHIFT.
             */
            GenericHydrogen15ShiftTautomerization();
        };
    } // namespace Chem
} // namespace CDPL

#endif // CDPL_CHEM_GENERICHYDROGEN15SHIFTTAUTOMERIZATION_HPP
