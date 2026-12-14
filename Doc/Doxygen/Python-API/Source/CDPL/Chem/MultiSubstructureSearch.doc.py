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
# \brief Evaluates a boolean expression over multiple substructure queries against a target molecular graph.
# 
# Substructure query molecular graphs are added via addSubstructure() and referenced in the boolean expression by their one-based insertion order (e.g. <tt>"1 AND (2 OR NOT 3)"</tt>). The expression is parsed by setup() and subsequently evaluated for each target molecular graph passed to matches(). A dry run that is just testing whether an expression is valid can be carried out using the method validate().
# 
# \since 1.2
# 
class MultiSubstructureSearch(Boost.Python.instance):

    ##
    # \brief Constructs and initializes a <tt>MultiSubstructureSearch</tt> instance.
    # 
    def __init__() -> None: pass

    ##
    # \brief Returns the numeric identifier (ID) of the wrapped C++ class instance.
    # 
    # Different Python \c MultiSubstructureSearch instances may reference the same underlying C++ class instance. The commonly used Python expression
    # <tt>a is not b</tt> thus cannot tell reliably whether the two \c MultiSubstructureSearch instances \e a and \e b reference different C++ objects. 
    # The numeric identifier returned by this method allows to correctly implement such an identity test via the simple expression
    # <tt>a.getObjectID() != b.getObjectID()</tt>.
    # 
    # \return The numeric ID of the internally referenced C++ class instance.
    # 
    def getObjectID() -> int: pass

    ##
    # \brief Appends a substructure query to the internal substructure list.
    # 
    # The query receives the 1-based identifier equal to the new value of getNumSubstructures(), which is how it is referenced in the boolean expression.
    # 
    # \param molgraph The substructure query molecular graph.
    # 
    def addSubstructure(molgraph: MolecularGraph) -> None: pass

    ##
    # \brief Returns the number of stored substructure queries.
    # 
    # \return The number of stored substructure queries.
    # 
    def getNumSubstructures() -> int: pass

    ##
    # \brief Removes all stored substructure queries and clears the compiled expression.
    # 
    def clear() -> None: pass

    ##
    # \brief Evaluates the configured boolean substructure expression against the target molecular graph <em>molgraph</em>.
    # 
    # \param molgraph The target molecular graph.
    # 
    # \return <tt>True</tt> if the boolean expression evaluates to True for <em>molgraph</em>, and <tt>False</tt> otherwise (also <tt>False</tt> when no expression has been compiled by setup() yet).
    # 
    def matches(molgraph: MolecularGraph) -> bool: pass

    ##
    # \brief Compiles the boolean substructure expression <em>qry_expr</em>.
    # 
    # Substructure identifiers in the expression are one-based and refer to the order in which queries were added via addSubstructure(). Supported operators are <tt>AND</tt>, <tt>OR</tt>, <tt>XOR</tt> and <tt>NOT</tt>.
    # 
    # \param qry_expr The boolean expression to compile (an empty string clears the compiled expression).
    # 
    def setup(qry_expr: str = '') -> None: pass

    ##
    # \brief Validates the syntax of <em>qry_expr</em> without compiling it for evaluation.
    # 
    # \param qry_expr The expression to validate.
    # \param max_substr_id Largest accepted substructure identifier (expressions with larger identifiers values are rejected).
    # 
    # \return An empty string if <em>qry_expr</em> is well-formed, otherwise an error message describing the failure.
    # 
    def validate(qry_expr: str, max_substr_id: int) -> str: pass

    objectID = property(getObjectID)

    numSubstructures = property(getNumSubstructures)
