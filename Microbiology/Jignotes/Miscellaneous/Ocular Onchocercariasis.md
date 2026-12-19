---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 616
---

# Ocular Onchocercariasis

### Etiology and Transmission
**Causative Agent:** [[Onchocerca volvulus]] (a tissue-dwelling filarial nematode) 
**Common Name of Disease:** River blindness or [[Onchocerciasis]] 
**Vector:** Infected female blackfly belonging to the Simulium species. 
**Infective Stage:** L3 filariform larva

> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Onchocerca volvulus highlighting the migration of microfilariae from subcutaneous nodules to the eye

### Pathogenesis
The pathology of ocular onchocerciasis is primarily driven by the host's immune system responding to the parasite:
*   Following the bite of an infected blackfly, the larvae develop into adult worms that reside in coiled, tangled masses within subcutaneous nodules called onchocercomas.
*   The adult females release thousands of highly motile [[Brugia Malayi#Microfilariae|microfilariae]] daily.
*   These microfilariae migrate through the subcutaneous tissue and lymphatics, eventually penetrating the structures of the eye.
*   Live microfilariae cause minimal inflammation; however, the death of these microfilariae within the ocular tissues triggers a severe, chronic [[Termination of Acute Inflammatory Response|inflammatory response]]. 
*   This intense inflammation leads to progressive scarring, tissue opacity, and irreversible visual impairment.

### Clinical Manifestations
While the disease has systemic features, the ocular complications are the most severe and debilitating.

#### Ocular Manifestations (River Blindness)
The migration of microfilariae into the eye produces a spectrum of damaging inflammatory conditions:
*   **Cornea:** Sclerosing keratitis (progressive scarring and opacification of the cornea).
*   **Anterior Chamber/Uvea:** [[Anterior uveitis]] and iridocyclitis. 
*   **Retina/Choroid:** Chorioretinitis (inflammation of the choroid and retina).
*   **Optic Nerve:** [[Optic Neuritis]] (inflammation of the optic nerve leading to atrophy).
*   **Ultimate Outcome:** If left untreated, the cumulative damage results in complete [[blindness]].

#### Extra-Ocular Manifestations
*   **Onchocercoma:** Firm, painless, and movable subcutaneous nodules harboring adult worms.
*   **Leopard skin:** Depigmented macules on the skin, typically seen on the lower extremities.
*   **Hanging groin:** Loss of skin elasticity leading to sagging folds of skin in the inguinal region.
*   **Dermatitis:** Severe, debilitating pruritus (intense itching).

### Diagnostic Features of Onchocerciasis
| Feature | Description |
| :--- | :--- |
| **Causative Agent** | *Onchocerca volvulus* |
| **Vector** | Blackfly (Simulium species) |
| **Primary Target Organs** | Skin, Subcutaneous tissue, Eye |
| **Diagnostic Specimen** | Skin snips or biopsy |
| **Morphology of Microfilariae** | Non-sheathed, non-periodic, nuclei do not extend to the tail tip |
| **Drug of Choice** | [[Ivermectin]] |

### Laboratory Diagnosis
*   **Skin snips technique:** This is the gold standard for diagnosis. A small piece of skin (1 to 3 mm) is excised using a sterile scalpel blade (usually from the iliac crests, calves, or shoulders). The biopsy tissue is incubated in saline to allow the microfilariae to emerge. The fluid is then examined via direct microscopy.
*   **Microscopy Details:** Following Giemsa stain or hematoxylin and eosin stain, the microfilariae are identified by their lack of a sheath and the absence of nuclei at the tail tip.
*   **Histopathology:** Biopsy of the subcutaneous nodules can demonstrate the presence of coiled adult worms inside the onchocercoma.
*   **Serology:** Use of cocktail recombinant antigens or an IgG4 specific dipstick assay to detect specific antibodies indicating active infection.

**Mnemonic for Onchocerciasis Manifestations:**
**BLIND**
*   **B**lackfly vector (Simulium)
*   **L**eopard skin (depigmentation)
*   **I**vermectin (Drug of choice)
*   **N**odules (Onchocercoma)
*   **D**amage to eyes (River blindness)

### Treatment and Management
*   **Medical Therapy:** Ivermectin is the [[Drugs for Threadworm#Drug of Choice|drug of choice]]. It acts as a potent microfilaricide (kills the microfilariae) and paralyzes the reproductive tract of the adult female worms, effectively halting the progression of ocular onchocerciasis and preventing blindness.
*   **Alternative/Adjunct Therapy:** [[Doxycycline]] is used to target Wolbachia, an endosymbiotic bacterium essential for the survival and reproduction of the adult filarial worms.
*   **Surgical Management:** Nodulectomy (surgical excision of the onchocercomas) is performed to remove the adult worms, thereby eliminating the source of continuous microfilariae production.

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
