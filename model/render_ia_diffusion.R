options(scipen = 999)
stopifnot(file.exists("ia_diffusion.Rmd"))
rmarkdown::render("ia_diffusion.Rmd", output_dir="output/pdf", quiet=TRUE,
                  intermediates_dir="tmp/pdfs/ia_diffusion",
                  envir=new.env(parent=globalenv()))
