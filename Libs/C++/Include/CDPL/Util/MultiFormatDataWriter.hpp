/* 
 * MultiFormatDataWriter.hpp 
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
 * \brief Definition of class CDPL::Util::MultiFormatDataWriter.
 */

#ifndef CDPL_UTIL_MULTIFORMATDATAWRITER_HPP
#define CDPL_UTIL_MULTIFORMATDATAWRITER_HPP

#include <string>
#include <functional>
#include <memory>

#include "CDPL/Base/DataIOManager.hpp"
#include "CDPL/Base/Exceptions.hpp"


namespace CDPL
{

    namespace Util
    {

        /**
         * \brief Base::DataWriter implementation that auto-dispatches to a format-specific writer registered with Base::DataIOManager.
         *
         * The format is detected from the file extension or explicitly provided as a string or
         * Base::DataFormat instance. The writer exposes the standard Base::DataWriter interface and forwards
         * all operations to the underlying format-specific writer instance.
         *
         * \tparam DataType The data type to write.
         */
        template <typename DataType>
        class MultiFormatDataWriter : public Base::DataWriter<DataType>
        {

          public:
            /**
             * \brief A reference-counted smart pointer [\ref SHPTR] for dynamically allocated \c %MultiFormatDataWriter instances.
             */
            typedef std::shared_ptr<MultiFormatDataWriter> SharedPointer;

            /**
             * \brief Constructs a \c %MultiFormatDataWriter instance for the file \a file_name using the format deduced from the file name extension.
             * \param file_name The output file path.
             * \param mode Flags specifying the file open mode.
             * \throw Base::IOError if no output handler for the file extension is registered.
             */
            MultiFormatDataWriter(const std::string& file_name,
                                  std::ios_base::openmode mode = std::ios_base::in | std::ios_base::out |
                                  std::ios_base::trunc | std::ios_base::binary);

            /**
             * \brief Constructs a \c %MultiFormatDataWriter instance for the file \a file_name using the format identified by \a fmt_str.
             * \param file_name The output file path.
             * \param fmt_str The format identifier (e.g. the file extension associated with the format).
             * \param mode Flags specifying the file open mode.
             * \throw Base::IOError if no output handler for \a fmt_str is registered.
             */
            MultiFormatDataWriter(const std::string& file_name, const std::string& fmt_str,
                                  std::ios_base::openmode mode = std::ios_base::in | std::ios_base::out |
                                  std::ios_base::trunc | std::ios_base::binary);

            /**
             * \brief Constructs a \c %MultiFormatDataWriter instance for the file \a file_name using the format described by \a fmt.
             * \param file_name The output file path.
             * \param fmt The Base::DataFormat instance describing the format.
             * \param mode Flags specifying the file open mode.
             * \throw Base::IOError if no output handler for \a fmt is registered.
             */
            MultiFormatDataWriter(const std::string& file_name, const Base::DataFormat& fmt,
                                  std::ios_base::openmode mode = std::ios_base::in | std::ios_base::out |
                                  std::ios_base::trunc | std::ios_base::binary);

            /**
             * \brief Constructs a \c %MultiFormatDataWriter instance for the output stream \a os using the format identified by \a fmt_str.
             * \param os The output stream.
             * \param fmt_str The format identifier (e.g. the file extension associated with the format).
             * \throw Base::IOError if no output handler for \a fmt_str is registered.
             */
            MultiFormatDataWriter(std::ostream& os, const std::string& fmt_str);

            /**
             * \brief Constructs a \c %MultiFormatDataWriter instance for the output stream \a os using the format described by \a fmt.
             * \param os The output stream.
             * \param fmt The Base::DataFormat instance describing the format.
             * \throw Base::IOError if no output handler for \a fmt is registered.
             */
            MultiFormatDataWriter(std::ostream& os, const Base::DataFormat& fmt);

            MultiFormatDataWriter(const MultiFormatDataWriter&) = delete;

            MultiFormatDataWriter& operator=(const MultiFormatDataWriter&) = delete;

            /**
             * \brief Returns the output data format descriptor.
             * \return The data format descriptor.
             */
            const Base::DataFormat& getDataFormat() const;

            /**
             * \brief Writes \a obj via the wrapped writer.
             * \param obj The object to write.
             * \return A reference to itself.
             */
            MultiFormatDataWriter& write(const DataType& obj);

            /**
             * \brief Closes the wrapped writer (and the underlying file stream if owned).
             */
            void close();

            /**
             * \brief Tells whether the writer is in a good (writable) state.
             * \return A non-\c nullptr pointer if the writer is in a good state, and \c nullptr otherwise.
             */
            operator const void*() const;

            /**
             * \brief Tells whether the writer is in a bad (non-writable) state.
             * \return \c true if the writer is in a bad state, and \c false otherwise.
             */
            bool operator!() const;

          private:
            void init();

            typedef typename Base::DataWriter<DataType>::SharedPointer WriterPtr;

            WriterPtr        writerPtr;
            Base::DataFormat dataFormat;
        };
    } // namespace Util
} // namespace CDPL


// Implementation

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::MultiFormatDataWriter(const std::string& file_name, std::ios_base::openmode mode)
{

    const auto& handler = Base::DataIOManager<DataType>::getOutputHandlerByFileName(file_name);

    if (!handler)
        throw Base::IOError("MultiFormatDataWriter: could not deduce data format of '" + file_name + "'");

    writerPtr = handler->createWriter(file_name, mode);
    dataFormat = handler->getDataFormat();

    init();
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::MultiFormatDataWriter(const std::string& file_name, const std::string& fmt,
                                                                   std::ios_base::openmode mode)
{
    const auto& handler = Base::DataIOManager<DataType>::getOutputHandlerByFileExtension(fmt);

    if (!handler)
        throw Base::IOError("MultiFormatDataWriter: could not find handler for format '" + fmt + "'");

    writerPtr = handler->createWriter(file_name, mode);
    dataFormat = handler->getDataFormat();
    
    init();
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::MultiFormatDataWriter(const std::string& file_name, const Base::DataFormat& fmt,
                                                                   std::ios_base::openmode mode):
    dataFormat(fmt)
{
    const auto& handler = Base::DataIOManager<DataType>::getOutputHandlerByFormat(fmt);

    if (!handler)
        throw Base::IOError("MultiFormatDataWriter: could not find handler for format '" + fmt.getName() + "'");

    writerPtr = handler->createWriter(file_name, mode);
    
    init();
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::MultiFormatDataWriter(std::ostream& os, const std::string& fmt)
{
    const auto& handler = Base::DataIOManager<DataType>::getOutputHandlerByFileExtension(fmt);

    if (!handler)
        throw Base::IOError("MultiFormatDataWriter: could not find handler for format '" + fmt + "'");

    writerPtr = handler->createWriter(os);
    dataFormat = handler->getDataFormat();

    init();
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::MultiFormatDataWriter(std::ostream& os, const Base::DataFormat& fmt):
    dataFormat(fmt)
{
    const auto& handler = Base::DataIOManager<DataType>::getOutputHandlerByFormat(fmt);

    if (!handler)
        throw Base::IOError("MultiFormatDataWriter: could not find handler for format '" + fmt.getName() + "'");

    writerPtr = handler->createWriter(os);

    init();
}

template <typename DataType>
const CDPL::Base::DataFormat& CDPL::Util::MultiFormatDataWriter<DataType>::getDataFormat() const
{
    return dataFormat;
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>&
CDPL::Util::MultiFormatDataWriter<DataType>::write(const DataType& obj)
{
    writerPtr->write(obj);
    return *this;
}

template <typename DataType>
void CDPL::Util::MultiFormatDataWriter<DataType>::close()
{
    writerPtr->close();
}

template <typename DataType>
CDPL::Util::MultiFormatDataWriter<DataType>::operator const void*() const
{
    return writerPtr->operator const void*();
}

template <typename DataType>
bool CDPL::Util::MultiFormatDataWriter<DataType>::operator!() const
{
    return writerPtr->operator!();
}

template <typename DataType>
void CDPL::Util::MultiFormatDataWriter<DataType>::init()
{
    writerPtr->setParent(this);
    writerPtr->registerIOCallback(std::bind(&Base::DataIOBase::invokeIOCallbacks, this, std::placeholders::_2));
}

#endif // CDPL_UTIL_MULTIFORMATDATAWRITER_HPP
