---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 339
---

# Superantigens

### Definition and Core Concepts
*   Superantigens are specialized molecules that can interact with [[Antigen Presenting Cells|antigen-presenting cells]] (APCs) and [[T-lymphocytes]] in a highly non-specific manner.
*   Unlike conventional antigens, they do not require standard endocytic processing or intracellular degradation by the antigen-presenting cells to trigger an immune response.

### Mechanism of Action
*   **Binding Site:** Normal antigens bind specifically within the antigen-binding groove located between the α and β chains of the T-cell receptor (TCR). In contrast, superantigens bind laterally to the outside of the MHC class II molecules on the APC and specifically to the Vβ domain of the T-cell receptor.
*   **Polyclonal Activation:** This unique binding mechanism bypasses the usual specific antigen recognition process, resulting in the polyclonal activation of a massive number of T-lymphocytes (and in some contexts, [[B cells]]).
*   **Cytokine Storm:** The activation of such a large percentage of T-lymphocytes triggers an exaggerated immune response characterized by the massive release of [[Cytokines|cytokines]].
*   **Clinical Consequence:** The resulting cytokine storm can lead to severe immuno-modulation, overwhelming systemic inflammation, and a profound shock state.

> [!warning] Diagram Alert
> diagram comparing the normal antigen presentation in the mhc-tcr groove versus the lateral binding of a superantigen to the mhc class ii and tcr v-beta domain

### Examples of Superantigens
A wide variety of pathogens, including bacteria, viruses, and fungi, are capable of producing superantigens.

| Pathogen Category | Pathogen Source | Specific Superantigen |
| :--- | :--- | :--- |
| **Bacteria** | *[[Staphylococcus aureus]]* | Toxic shock syndrome toxin-1 (TSST-1) |
| | | Exfoliative toxin |
| | | Staphylococcal enterotoxins |
| | *[[Streptococcus pyogenes]]* | Streptococcal pyrogenic exotoxin (SPE)-A and C |
| | *Mycoplasma arthritidis* | Mycoplasma arthritidis mitogen-1 |
| | *Yersinia* species | *Yersinia enterocolitica* and *Yersinia pseudotuberculosis* antigens |
| **Viruses** | [[Epstein-Barr virus]] (EBV) | Epstein-Barr virus associated superantigen |
| | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV) | Cytomegalovirus associated superantigen |
| | [[Rabies virus]] | Rabies nucleocapsid |
| | [[Human immunodeficiency virus]] (HIV)| HIV encoded superantigen (nef - negative regulatory factor) |
| **Fungi** | *[[Malassezia furfur]]* | Fungal superantigen |

### Diseases Associated with Superantigens
The massive immune system overactivation caused by superantigens is implicated in several severe clinical syndromes:
*   **[[Toxic shock syndrome]] (TSS):** Primarily mediated by TSST-1 from *Staphylococcus aureus* or pyrogenic exotoxins from *Streptococcus pyogenes*.
*   **[[Food poisoning]] / [[Acute Diarrhoeal Diseases|Gastroenteritis]]:** Driven by staphylococcal enterotoxins.
*   **Scalded skin syndrome:** Triggered by the exfoliative toxin of *Staphylococcus aureus*.
*   **Rare Inflammatory/Autoimmune Conditions:**
    *   [[Atopic dermatitis]]
    *   Kawasaki syndrome
    *   [[Psoriasis]]
    *   Acute disseminated encephalomyelitis

### Mnemonic
To easily remember the major bacterial sources of superantigens, think of the acronym **SMY** (**S**uper **M**icrobes **Y**ell):
*   **S** - *Staphylococcus aureus* & *Streptococcus pyogenes*
*   **M** - *Mycoplasma arthritidis*
*   **Y** - *Yersinia* species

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
