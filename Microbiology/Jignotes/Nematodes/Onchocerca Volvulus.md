---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 316
---

# Onchocerca Volvulus

### Classification and Habitat
*   **Phylum:** Nemathelminths (Roundworms)
*   **Class:** Somatic Nematodes / Filarial nematodes
*   **Primary Habitat in Humans:** Subcutaneous tissue and Skin dermis; can also migrate to the Eye. 

### Morphology

#### 1. Adult Worms
*   **Appearance:** Slender and thread-like (nematode). 
*   **Size:** Females are exceptionally long, measuring 35–50 cm in length, whereas males are considerably smaller.
*   **Location:** Found tightly coiled within subcutaneous nodules known as Onchocercomata (singular: Onchocercoma).

#### 2. Microfilariae
*   **Location:** Predominantly found in the skin dermis (90%), but can rarely be seen in subcutaneous nodules, [[blood]], sputum, or urine.
*   **Periodicity:** Non-periodic (found in the skin at all times of the day).
*   **Diagnostic Features:**

| Feature | Description |
| :--- | :--- |
| **Size** | 200–360 µm long |
| **Sheath** | Unsheathed microfilaria |
| **Tail Tip** | Pointed tail tip |
| **Nuclei** | **No nuclei** in the tail region |

> [!warning] Diagram Alert
> morphological comparison of microfilariae showing onchocerca volvulus with an unsheathed body and a pointed tail tip lacking nuclei

### Life Cycle
*   **Definitive Host:** Man
*   **Intermediate Host / Vector:** Simulium flies (commonly known as Blackflies or Buffalo gnats).
*   **Infective Form:** L3 filariform larva (Third-stage larva).
*   **Mode of Transmission:** Transmitted via the bite of an infected female Simulium fly during a blood meal.

**Life Cycle Steps:**
1.  Infected Blackflies inject L3 filariform larva into the human skin during a blood meal.
2.  Larvae develop into adult worms and settle in the subcutaneous tissue, forming fibrous subcutaneous nodules.
3.  Adult females release thousands of [[Brugia Malayi#Microfilariae|microfilariae]] that migrate primarily through the skin dermis and occasionally the eye.
4.  Another Simulium fly takes a blood meal, ingesting the microfilariae.
5.  Inside the fly, the microfilariae develop into the infective L3 filariform larva, completing the cycle.

### Pathogenesis and Clinical Features
Infection by *O. volvulus* leads to a chronic disease known as [[Onchocerciasis]]. The pathology is primarily driven by the severe allergic inflammatory response against dead or dying microfilariae. 

*   **Subcutaneous Nodules (Onchocercoma):** Painless, firm, mobile nodules containing coiled adult worms. Commonly found over bony prominences.
*   **Ocular Manifestations (River Blindness):** Migration of microfilariae into the eye causes intense inflammation, leading to sclerosing keratitis, [[Anterior Uveitis|uveitis]], and ultimately [[blindness]].
*   **Dermatological Manifestations:**
    *   **Pruritus:** Severe, intractable itching.
    *   **Leopard skin:** Patchy depigmentation of the skin, typically seen on the lower extremities.
    *   **Sowda:** A localized, hyperreactive form of onchocerciasis presenting with intensely itchy, darkened skin lesions.
    *   **Hanging groin:** Loss of skin elasticity in the inguinal region, leading to sagging folds of skin and associated lymphadenopathy.

### Laboratory Diagnosis

| Diagnostic Method | Details and Application |
| :--- | :--- |
| **Skin Snips Technique** | **Gold standard.** Small slices of [[epidermis]] (1–3 mm) are taken (most common sites: iliac crests, calves, or shoulders). Snips are incubated in saline; emerging microfilariae are examined directly or stained with Giemsa stain or Hematoxylin and eosin stain. |
| **Mazzotti Skin Test** | Application of [[Diethylcarbamazine#Diethylcarbamazine\|Diethylcarbamazine]] (DEC) as a patch test. Causes a localized allergic reaction (pruritus and rash) due to the localized killing of microfilariae. |
| **Serology** | Cocktail of recombinant antigens detected via [[Enzyme-Linked Immunosorbent Assay\|ELISA]]. An IgG4 specific dip stick assay is useful for differentiating active from past infections. |
| **Biopsy / Nodule Excision** | Histopathological examination of excised subcutaneous nodules to demonstrate adult worms (less sensitive than skin snips). |

> [!warning] Diagram Alert
> diagnostic workflow for onchocerca volvulus showing skin snip procedure and microscopic identification of microfilariae

### Treatment
*   **Drug of Choice:** [[Ivermectin]] is highly effective against the microfilariae and prevents disease progression, particularly River blindness. It acts by interfering with the nervous system and muscle function of the parasite.
*   *Note:* Diethylcarbamazine (DEC) is generally contraindicated or highly controversial for systemic use in onchocerciasis due to the severe, potentially fatal Mazzotti reaction (systemic allergic response to mass microfilariae death), though it is used in the localized patch test for diagnosis.
*   **Surgical Management:** Nodulectomy (surgical removal of Onchocercoma) reduces the adult worm burden.

### Mnemonic for *Onchocerca volvulus* Features
**"BLACK RIVER"**
*   **B** - Blackflies (*Simulium*) are the vector.
*   **L** - Leopard skin (depigmentation feature).
*   **A** - Allergic reaction to dead microfilariae causes symptoms.
*   **C** - Corneal damage leading to blindness.
*   **K** - **K**ills microfilariae: Ivermectin is the treatment.
*   **RIVER** - Causes River Blindness.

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
