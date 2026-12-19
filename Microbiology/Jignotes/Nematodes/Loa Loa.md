---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 315
---

# Loa Loa

### Classification and Overview
**Loa loa** is a medically important tissue and blood-dwelling parasite belonging to the group of Nematodes (roundworms). It is classified as a filarial nematode that primarily inhabits the subcutaneous tissue of the human host. 

*   **Common Name:** African eye worm
*   **Definitive Host:** Man
*   **Intermediate Host (Vector):** Deer fly or Mango fly (Chrysops species)
*   **Infective Form:** L3 larva (Filariform larva)
*   **Mode of Transmission:** Bite of an infected *Chrysops* fly during a blood meal.

---

### Morphology

#### 1. Adult Worm
*   **Appearance:** Thread-like, cylindrical, and whitish in color.
*   **Habitat:** They migrate actively through the subcutaneous tissue and occasionally across the subconjunctiva of the eye.
*   **Lifespan:** Adults can live for several years (up to 15 years) in the human host.

#### 2. Microfilariae
The adult female produces live embryos known as [[Brugia Malayi#Microfilariae|microfilariae]], which migrate into the bloodstream.
*   **Sheath:** Present (sheathed microfilaria).
*   **Periodicity:** **Diurnal periodicity** (they appear in the peripheral blood circulation primarily during the daytime, peaking between 10:00 AM and 2:00 PM, correlating with the biting habits of the day-biting *Chrysops* fly).
*   **Tail morphology:** The tail gradually tapers, and the **nuclei extend continuously to the tip of the tail** (an important identifying feature).

> [!warning] Diagram Alert
> microscopic appearance of loa loa microfilaria with sheath and continuous nuclei to the tail tip

---

### Life Cycle

The life cycle is complex and requires two hosts:
1.  **Infection:** The infected Chrysops species takes a blood meal from a human, introducing the infective L3 larva into the skin.
2.  **Maturation:** The larvae migrate to the subcutaneous tissue and mature into adult worms over several months.
3.  **Reproduction:** Adult worms mate and the females release sheathed microfilariae into the bloodstream.
4.  **Vector Uptake:** A new *Chrysops* fly takes a blood meal during the day, ingesting the circulating microfilariae.
5.  **Development in Vector:** Inside the fly, the microfilariae shed their sheaths, penetrate the midgut, and migrate to the thoracic muscles where they develop from L1 to L2, and finally to the infective L3 larva. The L3 larvae migrate to the fly's proboscis, ready to infect the next human host.

> [!warning] Diagram Alert
> life cycle of loa loa showing human and deer fly stages

---

### Pathogenesis and Clinical Features

Most infections are asymptomatic. When symptomatic, the clinical manifestations are primarily due to the localized allergic reaction to the migrating adult worms or their metabolic products.

*   **Calabar swellings (Fugitive Swellings):** 
    *   Classic manifestation of *Loa loa* infection.
    *   These are localized, non-pitting, transient, and painful erythematous subcutaneous edemas.
    *   Most commonly occur on the extremities (wrists and ankles).
    *   They appear suddenly, last for a few days to weeks, and subside spontaneously, only to reappear at a different site.
*   **Ocular Loiasis:**
    *   The adult worm visibly and painfully migrates across the subconjunctiva of the eye.
    *   Causes intense eye pain, itching, light sensitivity, and [[conjunctivitis]]. 
    *   The migration takes only a few hours and usually leaves no permanent eye damage.
*   **Systemic Manifestations:**
    *   Intense pruritus (itching).
    *   Urticaria and muscle/joint pain.
*   **Complications:**
    *   **Encephalopathy:** A rare but potentially fatal complication that can occur *following* treatment if the patient has a very high microfilaremia load, leading to massive parasite death, capillary blockage, and intense inflammatory response in the central nervous system.

---

### Laboratory Diagnosis

#### 1. Parasitological Diagnosis (Microscopy)
*   **Specimen:** Peripheral blood.
*   **Timing:** Blood must be collected during the daytime (between 10 AM and 2 PM) due to the parasite's diurnal periodicity.
*   **Technique:** Thick and thin blood smears stained with Giemsa stain or Leishman's stain.
*   **Findings:** Demonstration of sheathed microfilariae with a continuous row of nuclei extending to the very tip of the tail.

#### 2. Worm Extraction
*   **Surgical extraction:** Identification of the adult worm after it is surgically extracted from the subconjunctiva or subcutaneous tissue.

#### 3. Supportive Findings
*   **[[Pulmonary Eosinophilia|Eosinophilia]]:** Profound elevation of eosinophils in the peripheral blood.
*   **Elevated IgE:** High serum levels of immunoglobulin E (IgE).

#### 4. Advanced Techniques
*   **Serology:** Antigen and antibody detection methods (ELISA) are available but may cross-react with other filarial nematodes.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can detect specific parasitic DNA in the blood.

### Key Differential Features of Microfilariae

| Feature | *Wuchereria bancrofti* | *Brugia malayi* | *Loa loa* |
| :--- | :--- | :--- | :--- |
| **Vector** | Mosquito (Culex/Anopheles) | Mosquito (Mansonia/Anopheles) | Deer fly (*Chrysops*) |
| **Periodicity** | Nocturnal | Nocturnal / Sub-periodic | Diurnal |
| **Sheath** | Present | Present | Present |
| **Tail Nuclei** | Tail tip free from nuclei | Two distinct nuclei at the tip | **Continuous nuclei up to the tip** |

---

### Treatment

*   **Medical Therapy:** 
    *   **[[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC):** The drug of choice. It kills both microfilariae and adult worms.
    *   **Precaution:** In patients with high microfilaremia, DEC can cause severe allergic reactions and fatal encephalopathy. In such cases, microfilarial load must be reduced first (via apheresis or administering [[Albendazole]] / [[Ivermectin]] prior to DEC).
*   **Surgical Therapy:**
    *   Simple surgical extraction of the adult worm when it is migrating across the eye or superficially under the skin.

> **Mnemonic for Loa Loa:**
> **C-D-E**
> **C**hrysops (Vector)
> **D**iurnal periodicity / **D**EC (Treatment)
> **E**ye worm / **E**osinophilia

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
