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
# \brief Singleton class that serves as a global registry for Pharm.PharmacophoreInputHandler and Pharm.PharmacophoreOutputHandler implementation instances.
# 
# <tt>PharmacophoreIOManager</tt> provides static methods for the registration and lookup of Pharm.PharmacophoreInputHandler and Pharm.PharmacophoreOutputHandler implementation instances that handle different input and output storage formats.
# 
# Input and output handlers are registered by the methods registerInputHandler() and registerOutputHandler() which expect  an instance of the respective handler implementation as an argument (please note that the registered instance <em>must not be destroyed</em> as long as it is accessible via the <tt>PharmacophoreIOManager</tt> interface!).
# 
# For the removal of registered handlers the unregisterInputHandler() and unregisterOutputHandler() family of overloaded methods is provided which accept the registered handler instance, the handler index or the handled data format as an argument.
# 
# Registered input handlers can be queried by the methods getInputHandlerByFormat(), getInputHandlerByName(), getInputHandlerByFileExtension() and getInputHandlerByMimeType(), which allow to find a suitable handler for a given data format, data format name, file extension or mime-type. For the registered output handlers similar methods are provided.
# 
# 
# 
class PharmacophoreIOManager(Boost.Python.instance):

    ##
    # \brief Mutable sequence of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    class InputHandlerSequence(Boost.Python.instance):

        ##
        # \brief Returns the registered Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the Pharm.PharmacophoreInputHandler implementation instance to return.
        # 
        # \return The Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        @staticmethod
        def __getitem__(idx: int) -> PharmacophoreInputHandler: pass

        ##
        # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the specified data format.
        # 
        # \param fmt Specifies the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
        # 
        # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the specified data format, or <tt>None</tt> if not available.
        # 
        @staticmethod
        def __getitem__(fmt: Base.DataFormat) -> PharmacophoreInputHandler: pass

        ##
        # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified name.
        # 
        # \param name Specifies the name of the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
        # 
        # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified name, or <tt>None</tt> if not available. 
        # 
        # \note The matching of the name is not case-sensitive.
        # 
        @staticmethod
        def __getitem__(name: str) -> PharmacophoreInputHandler: pass

        ##
        # \brief Unregisters the Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the Pharm.PharmacophoreInputHandler implementation instance to unregister.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        @staticmethod
        def __delitem__(idx: int) -> None: pass

        ##
        # \brief Unregisters the Pharm.PharmacophoreInputHandler implementation instance for the specified data format.
        # 
        # Only one handler instance at a time will be unregistered (in a first in - first out manner). If more than one handler instance has been registered for the given data format, the method has to be called multiple times to unregister all instances.
        # 
        # \param fmt Specifies the data format that is associated with the handler instance to unregister.
        # 
        # \return <tt>True</tt> if a handler instance for the specified data format was found and has been unregistered, and <tt>False</tt> otherwise.
        # 
        @staticmethod
        def __delitem__(fmt: Base.DataFormat) -> bool: pass

        ##
        # \brief Unregisters the specified Pharm.PharmacophoreInputHandler implementation instance.
        # 
        # \param handler The Pharm.PharmacophoreInputHandler implementation instance to unregister.
        # 
        # \return <tt>True</tt> if the handler instance was found and has been unregistered, and <tt>False</tt> otherwise.
        # 
        @staticmethod
        def __delitem__(handler: PharmacophoreInputHandler) -> bool: pass

        ##
        # \brief Returns the number of registered Pharm.PharmacophoreInputHandler implementation instances.
        # 
        # \return The number of registered Pharm.PharmacophoreInputHandler implementation instances.
        # 
        @staticmethod
        def __len__(: ) -> int: pass

    ##
    # \brief Mutable sequence of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    class OutputHandlerSequence(Boost.Python.instance):

        ##
        # \brief Returns the registered Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the Pharm.PharmacophoreOutputHandler implementation instance to return.
        # 
        # \return The Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>. 
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        @staticmethod
        def __getitem__(idx: int) -> PharmacophoreOutputHandler: pass

        ##
        # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the specified data format.
        # 
        # \param fmt Specifies the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
        # 
        # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the specified data format, or <tt>None</tt> if not available.
        # 
        @staticmethod
        def __getitem__(fmt: Base.DataFormat) -> PharmacophoreOutputHandler: pass

        ##
        # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified name.
        # 
        # \param name Specifies the name of the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
        # 
        # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified name, or <tt>None</tt> if not available. 
        # 
        # \note The matching of the name is not case-sensitive.
        # 
        @staticmethod
        def __getitem__(name: str) -> PharmacophoreOutputHandler: pass

        ##
        # \brief Unregisters the Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>.
        # 
        # \param idx The zero-based index of the Pharm.PharmacophoreOutputHandler implementation instance to unregister.
        # 
        # \throw Base.IndexError if <em>idx</em> is not in the range [0, \c len(self)).
        # 
        @staticmethod
        def __delitem__(idx: int) -> None: pass

        ##
        # \brief Unregisters the Pharm.PharmacophoreOutputHandler implementation instance for the specified data format.
        # 
        # Only one handler instance at a time will be unregistered (in a first in - first out manner). If more than one handler instance has been registered for the given data format, the method has to be called multiple times to unregister all instances.
        # 
        # \param fmt Specifies the data format that is associated with the handler instance to unregister.
        # 
        # \return <tt>True</tt> if a handler instance for the specified data format was found and has been unregistered, and <tt>False</tt> otherwise.
        # 
        @staticmethod
        def __delitem__(fmt: Base.DataFormat) -> bool: pass

        ##
        # \brief Unregisters the specified Pharm.PharmacophoreOutputHandler implementation instance.
        # 
        # \param handler The Pharm.PharmacophoreOutputHandler implementation instance to unregister.
        # 
        # \return <tt>True</tt> if the handler instance was found and has been unregistered, and <tt>False</tt> otherwise.
        # 
        @staticmethod
        def __delitem__(handler: PharmacophoreOutputHandler) -> bool: pass

        ##
        # \brief Returns the number of registered Pharm.PharmacophoreOutputHandler implementation instances.
        # 
        # \return The number of registered Pharm.PharmacophoreOutputHandler implementation instances.
        # 
        @staticmethod
        def __len__(: ) -> int: pass

    ##
    # \brief The sequence of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    inputHandlers = <CDPL.Pharm.InputHandlerSequence object>

    ##
    # \brief The number of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    numInputHandlers = 5

    ##
    # \brief The sequence of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    outputHandlers = <CDPL.Pharm.OutputHandlerSequence object>

    ##
    # \brief The number of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    numOutputHandlers = 0

    ##
    # \brief Registers the specified Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \param handler The Pharm.PharmacophoreInputHandler implementation instance to register.
    # 
    @staticmethod
    def registerInputHandler(handler: PharmacophoreInputHandler) -> None: pass

    ##
    # \brief Returns the registered Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Pharm.PharmacophoreInputHandler implementation instance to return.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumInputHandlers()).
    # 
    @staticmethod
    def getInputHandler(idx: int) -> PharmacophoreInputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the specified data format.
    # 
    # \param fmt Specifies the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the specified data format, or <tt>None</tt> if not available.
    # 
    @staticmethod
    def getInputHandlerByFormat(fmt: Base.DataFormat) -> PharmacophoreInputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified name.
    # 
    # \param name Specifies the name of the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified name, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the name is not case-sensitive.
    # 
    @staticmethod
    def getInputHandlerByName(name: str) -> PharmacophoreInputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified file extension.
    # 
    # \param file_ext Specifies the file extension of the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified file extension, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the file extension is not case-sensitive.
    # 
    @staticmethod
    def getInputHandlerByFileExtension(file_ext: str) -> PharmacophoreInputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the data format matching the extension of <em>file_name</em>.
    # 
    # \param file_name Specifies the file name for which to search for a data format that matches its extension.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the data format matching the extension of <em>file_name</em>, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the file extension is not case-sensitive.
    # 
    @staticmethod
    def getInputHandlerByFileName(file_name: str) -> PharmacophoreInputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified mime-type.
    # 
    # \param mime_type Specifies the mime-type of the data format that is associated with the requested Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreInputHandler implementation instance registered for the data format with the specified mime-type, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the mime-type is not case-sensitive.
    # 
    @staticmethod
    def getInputHandlerByMimeType(mime_type: str) -> PharmacophoreInputHandler: pass

    ##
    # \brief Unregisters the Pharm.PharmacophoreInputHandler implementation instance for the specified data format.
    # 
    # Only one handler instance at a time will be unregistered (in a first in - first out manner). If more than one handler instance has been registered for the given data format, the method has to be called multiple times to unregister all instances.
    # 
    # \param fmt Specifies the data format that is associated with the handler instance to unregister.
    # 
    # \return <tt>True</tt> if a handler instance for the specified data format was found and has been unregistered, and <tt>False</tt> otherwise.
    # 
    @staticmethod
    def unregisterInputHandler(fmt: Base.DataFormat) -> bool: pass

    ##
    # \brief Unregisters the Pharm.PharmacophoreInputHandler implementation instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Pharm.PharmacophoreInputHandler implementation instance to unregister.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumInputHandlers()).
    # 
    @staticmethod
    def unregisterInputHandler(idx: int) -> None: pass

    ##
    # \brief Unregisters the specified Pharm.PharmacophoreInputHandler implementation instance.
    # 
    # \param handler The Pharm.PharmacophoreInputHandler implementation instance to unregister.
    # 
    # \return <tt>True</tt> if the handler instance was found and has been unregistered, and <tt>False</tt> otherwise.
    # 
    @staticmethod
    def unregisterInputHandler(handler: PharmacophoreInputHandler) -> bool: pass

    ##
    # \brief Returns the number of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    # \return The number of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    @staticmethod
    def getNumInputHandlers(: ) -> int: pass

    ##
    # \brief Returns the sequence of registered Pharm.PharmacophoreInputHandler implementation instances.
    # \return The sequence of registered Pharm.PharmacophoreInputHandler implementation instances.
    # 
    @staticmethod
    def getInputHandlers(: ) -> InputHandlerSequence: pass

    ##
    # \brief Registers the specified Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \param handler The Pharm.PharmacophoreOutputHandler implementation instance to register.
    # 
    @staticmethod
    def registerOutputHandler(handler: PharmacophoreOutputHandler) -> None: pass

    ##
    # \brief Returns the registered Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Pharm.PharmacophoreOutputHandler implementation instance to return.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>. 
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumOutputHandlers()).
    # 
    @staticmethod
    def getOutputHandler(idx: int) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the specified data format.
    # 
    # \param fmt Specifies the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the specified data format, or <tt>None</tt> if not available.
    # 
    @staticmethod
    def getOutputHandlerByFormat(fmt: Base.DataFormat) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified name.
    # 
    # \param name Specifies the name of the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified name, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the name is not case-sensitive.
    # 
    @staticmethod
    def getOutputHandlerByName(name: str) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified file extension.
    # 
    # \param file_ext Specifies the file extension of the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified file extension, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the file extension is not case-sensitive.
    # 
    @staticmethod
    def getOutputHandlerByFileExtension(file_ext: str) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the data format matching the extension of <em>file_name</em>.
    # 
    # \param file_name Specifies the file name for which to search for a data format that matches its extension.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the data format matching the extension of <em>file_name</em>, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the file extension is not case-sensitive.
    # 
    @staticmethod
    def getOutputHandlerByFileName(file_name: str) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Returns the Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified mime-type.
    # 
    # \param mime_type Specifies the mime-type of the data format that is associated with the requested Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \return The Pharm.PharmacophoreOutputHandler implementation instance registered for the data format with the specified mime-type, or <tt>None</tt> if not available. 
    # 
    # \note The matching of the mime-type is not case-sensitive.
    # 
    @staticmethod
    def getOutputHandlerByMimeType(mime_type: str) -> PharmacophoreOutputHandler: pass

    ##
    # \brief Unregisters the Pharm.PharmacophoreOutputHandler implementation instance for the specified data format.
    # 
    # Only one handler instance at a time will be unregistered (in a first in - first out manner). If more than one handler instance has been registered for the given data format, the method has to be called multiple times to unregister all instances.
    # 
    # \param fmt Specifies the data format that is associated with the handler instance to unregister.
    # 
    # \return <tt>True</tt> if a handler instance for the specified data format was found and has been unregistered, and <tt>False</tt> otherwise.
    # 
    @staticmethod
    def unregisterOutputHandler(fmt: Base.DataFormat) -> bool: pass

    ##
    # \brief Unregisters the Pharm.PharmacophoreOutputHandler implementation instance at index <em>idx</em>.
    # 
    # \param idx The zero-based index of the Pharm.PharmacophoreOutputHandler implementation instance to unregister.
    # 
    # \throw Base.IndexError if <em>idx</em> is not in the range [0, getNumOutputHandlers()).
    # 
    @staticmethod
    def unregisterOutputHandler(idx: int) -> None: pass

    ##
    # \brief Unregisters the specified Pharm.PharmacophoreOutputHandler implementation instance.
    # 
    # \param handler The Pharm.PharmacophoreOutputHandler implementation instance to unregister.
    # 
    # \return <tt>True</tt> if the handler instance was found and has been unregistered, and <tt>False</tt> otherwise.
    # 
    @staticmethod
    def unregisterOutputHandler(handler: PharmacophoreOutputHandler) -> bool: pass

    ##
    # \brief Returns the number of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    # \return The number of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    @staticmethod
    def getNumOutputHandlers(: ) -> int: pass

    ##
    # \brief Returns the sequence of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # \return The sequence of registered Pharm.PharmacophoreOutputHandler implementation instances.
    # 
    @staticmethod
    def getOutputHandlers(: ) -> OutputHandlerSequence: pass
