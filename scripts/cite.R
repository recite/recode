.onAttach <- function(libname, pkgname) {
  citationInfo <- utils::citation(pkgname, lib.loc = libname)
  packageStartupMessage("Please cite as:\n",
                        paste(format(citationInfo, style = "text"), collapse = "\n"))
}
