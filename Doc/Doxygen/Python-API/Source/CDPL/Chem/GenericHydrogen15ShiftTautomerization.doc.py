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
# \brief Chem.TautomerizationRule implementation for the generation of tautomeric forms that result from proton migration between susceptible atoms separated by four bonds.
# 
class GenericHydrogen15ShiftTautomerization(PatternBasedTautomerizationRule):

    ##
    # \brief Constructs the rule and registers the corresponding 1,5-H-shift transformation patterns.
    # 
    # Numeric rule identifier: Chem.TautomerizationType.GENERIC_H_15_SHIFT.
    # 
    def __init__() -> None: pass

    ##
    # \brief Contructs a copy of the \c GenericHydrogen15ShiftTautomerization instance \a rule.
    # \param rule The \c GenericHydrogen15ShiftTautomerization instance to copy.
    # 
    def __init__(rule: GenericHydrogen15ShiftTautomerization) -> None: pass
