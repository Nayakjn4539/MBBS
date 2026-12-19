---
status: pending
tags: []
subject: Microbiology
topic: Microbial Genetics
up: 78
---

# Applications of Genetic Engineering

Genetic Engineering (also known as [[Recombinant DNA Technology]]) involves the deliberate modification of an organism's genetic information by directly altering its nucleic acid genome. By inserting genes into a suitable vector, scientists can express specific proteins of interest for widespread medical applications.

#### 1. Production of Vaccines
Preparation of safe and effective vaccines is achieved by utilizing [[DNA recombinant technology]] to produce a desired [[antigen]]. This antigen is then used as an immunogen in the vaccine to stimulate the production of a protective antibody within the host.
*   **Examples:**
    *   [[Hepatitis B vaccine]].
    *   Human papillomavirus vaccine ([[HPV vaccine]]).
    *   [[Rabies vaccine]].
    *   Bordetella pertussis vaccine.

#### 2. Production of Proteins Used in Therapy
Genetic engineering is extensively used to synthesize large quantities of pure human proteins that have significant therapeutic value.

| Therapeutic Protein | Clinical Application / Use |
| :--- | :--- |
| **Human growth hormone** | Treatment of [[growth hormone deficiency]]. |
| **[[Insulin]]** | Management of [[Diabetes Mellitus]]. |
| **[[Interferons]]** | Treatment of viral infections and certain malignancies. |
| **Interleukin-2** | [[Immunotherapy]] for cancers. |
| **Tumor necrosis factor** | Cancer targeted therapies. |
| **[[Coagulation Cascade)\|Factor VIII]]** | Management of [[Hemophilia A]]. |

*Mnemonic to remember therapeutic proteins:* **"HI, FIT"** -> **H**uman growth hormone, **I**nsulin, **F**actor VIII, **I**nterferons/Interleukin-2, **T**umor necrosis factor.

#### 3. Production of Antigens Used in Diagnostic Kits
Pure antigens utilized in various diagnostic techniques are synthesized using DNA recombinant technology.
*   These antigens are primarily used for antibody detection assays.
*   **Example:** Antigens specifically manufactured for [[Enzyme-Linked Immunosorbent Assay|ELISA]] kits.

#### 4. Gene Therapy
Genetic diseases can be cured by replacing a defective gene through the introduction of a normal gene into the patient.
*   **Ex vivo gene therapy:** The normal gene is cloned into vectors such as retroviruses (e.g., mouse leukaemia virus) or adenoviruses. Tissues removed from the patient are incubated with these genetically modified viruses to transfect them, and the transfected cells are then reintroduced into the patient via transfusion.
    *   *Classic Application:* Treatment of a severe immunodeficiency disease caused by the lack of the enzyme adenosine deaminase (ADA).
*   **In vivo gene therapy:** The step of incubating excised patient tissue is bypassed. Instead, the naked DNA or a virus vector is directly introduced into the patient's tissues.
    *   *Classic Applications:* Single gene defects like haemophilia and sickle cell anaemia.

#### 5. Creation of Transgenic Animals
Recombinant DNA technology can be used to artificially introduce foreign DNA into the genome of animals.
*   The process of introducing this DNA is called **transfection**.
*   The resulting recombinant animals are termed **transgenic animals** or **genetically modified organisms**.
*   **Application:** Transgenic mice are widely available and serve as essential models for a variety of biotechnological applications and in vivo disease studies.

> [!warning] Diagram Alert
> flowchart showing the applications of genetic engineering in medicine including vaccine production, therapeutic proteins, diagnostic kits, and gene therapy

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
