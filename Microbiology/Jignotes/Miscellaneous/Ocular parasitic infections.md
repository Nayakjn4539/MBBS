---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 613
---

### Ocular Parasitic Infections

Ocular parasitic infections are a diverse group of diseases caused by protozoa and helminths that invade the structures of the eye, leading to varied manifestations ranging from mild conjunctivitis to severe visual impairment and blindness. 

#### 1. Protozoal Infections of the Eye

**A. Acanthamoeba species**
*   **Pathogen:** A free-living amoeba found in soil, fresh water, and brackish water.
*   **Clinical Disease:** Causes [[Acanthamoeba keratitis]], a severe, painful, and sight-threatening infection of the cornea. 
*   **Transmission:** Strongly associated with the use of [[contact lenses]] and minor [[Corneal Diseases#Corneal Trauma|corneal trauma]].
*   **Diagnosis:** Corneal scrapings or [[cerebrospinal fluid]] (CSF) are examined via wet mount. Phase-contrast microscopy reveals trophozoites with spine-like acanthopodia and cysts with a wrinkled ectocyst.

**B. [[Toxoplasma gondii]]**
*   **Pathogen:** An obligate intracellular coccidian parasite.
*   **Clinical Disease:** Causes chorioretinitis (often termed [[ocular toxoplasmosis]]) and blurred vision. 
*   **Pathogenesis:** It is a major cause of blindness in newborns due to [[congenital toxoplasmosis]] (transplacental transmission). It can also occur as a severe opportunistic infection in immunocompromised patients (e.g., HIV/AIDS). 
*   **Diagnosis:** Sabin-Feldman dye test, [[Enzyme-Linked Immunosorbent Assay|ELISA]] for specific antibodies, or demonstration of tachyzoites and bradyzoites in tissue biopsies.

**C. Microsporidia**
*   **Pathogen:** Spore-forming, obligate intracellular eukaryotic parasites.
*   **Clinical Disease:** Acts as an opportunistic pathogen in HIV-positive patients, causing keratoconjunctivitis and distinct corneal lesions.
*   **Treatment:** Local application of topical itraconazole, [[metronidazole]], or topical propamidine.

> [!warning] Diagram Alert
> Flowchart showing the transmission pathways of ocular protozoa (e.g., contact lens contamination for Acanthamoeba vs. transplacental transmission for Toxoplasma) leading to specific eye pathologies

#### 2. Helminthic Infections of the Eye

**A. [[Onchocerca volvulus]]**
*   **Pathogen:** A filarial nematode residing in the skin and subcutaneous tissues.
*   **Clinical Disease:** The causative agent of River blindness (Onchocerciasis).
*   **Transmission:** Transmitted by the bite of infected blackflies (*Simulium* spp.).
*   **Pathogenesis:** Migrating [[Brugia Malayi#Microfilariae|microfilariae]] enter the ocular structures, causing severe inflammatory responses that eventually lead to sclerosing keratitis and blindness.

**B. [[Loa loa]]**
*   **Pathogen:** A filarial nematode known widely as the African eye worm.
*   **Clinical Disease:** Causes Calabar swellings and notable ocular manifestations. The adult worm characteristically migrates across the subconjunctival tissue of the eye.
*   **Transmission:** Transmitted by the bite of infected deerflies (*Chrysops* spp.).

**C. [[Taenia solium]] (Cysticercosis)**
*   **Pathogen:** A cyclophyllidean cestode (pork tapeworm).
*   **Clinical Disease:** Ingestion of eggs leads to the development of Cysticercus cellulosae larvae in tissues, causing ocular cysticercosis.
*   **Pathology:** The cysts can involve the eyelids, conjunctiva, and [[sclera]]. Symptoms include [[proptosis]], [[diplopia]], focal inflammation, and eventual loss of vision.
*   **Diagnosis:** Visualization of the parasite directly in the eye via fundoscopy. 

**D. Rare Nematode Infections**
*   **Dirofilaria conjunctivae:** An animal parasite transmitted by mosquito bites that can cause ocular manifestations in the sclera and conjunctiva of humans.
*   **Gnathostoma spinigerum:** Advanced L3 larvae can rarely migrate to ocular tissues and typically require surgical removal.

---

#### Summary Table: Major Ocular Parasites

| Parasite | Vector / Transmission Mode | Target/Manifestation in the Eye |
| :--- | :--- | :--- |
| *[[Acanthamoeba]]* spp. | Contaminated water / Contact lenses | Cornea (Acanthamoeba keratitis) |
| *Toxoplasma gondii* | Transplacental / Meat / Cat feces | Retina/Choroid (Chorioretinitis) |
| *Microsporidia* | Ingestion / Inhalation (Opportunistic) | Cornea/Conjunctiva (Keratoconjunctivitis) |
| *Onchocerca volvulus* | Blackfly bite | Cornea/Optic nerve (River blindness) |
| *Loa loa* | Deerfly bite | Subconjunctival space (African eye worm) |
| *Taenia solium* | Ingestion of eggs (fecal-oral) | Conjunctiva/Sclera/Orbit (Ocular cysticercosis) |

---

**Mnemonic to Remember Major Ocular Parasites:**
**"LOOK AT M E"**
*   **L** - Loa loa (African eye worm)
*   **O** - Onchocerca volvulus (River blindness)
*   **O** - Ocular cysticercosis (*Taenia solium*)
*   **K** - [[Keratitis]] (*Acanthamoeba*)
*   **AT** - Acanthamoeba & Toxoplasma gondii (Chorioretinitis)
*   **M** - Microsporidia (Keratoconjunctivitis)
*   **E** - Echinococcus (Rare orbital involvement)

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
