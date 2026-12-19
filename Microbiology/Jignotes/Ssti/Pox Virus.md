---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 582
---

# Pox Virus infection

### General Properties of Poxviruses

**Poxviridae** is a family of large, genetically complex viruses that primarily cause vesicular and nodular skin lesions. 

*   **Size & Shape:** They are the largest of all human viruses. Under an [[electron microscope]], they have a complex, brick-shaped or oval appearance. 
*   **Genome:** They possess a linear, double-stranded DNA (dsDNA) genome.
*   **Structure:** The nucleocapsid has a characteristic biconcave or dumbbell-shaped DNA core surrounded by a core wall. They lack typical icosahedral or helical symmetry.
*   **Replication:** Unlike other DNA viruses, poxviruses replicate entirely in the host cell cytoplasm. They carry their own DNA-dependent RNA polymerase to initiate transcription.
*   **Microscopy:** Replication leads to the formation of characteristic intracytoplasmic inclusion bodies in infected cells.

> [!warning] Diagram Alert
> Poxvirus structure showing brick shape, dumbbell-shaped DNA core, and outer envelope

***Mnemonic for Poxvirus properties:***
**POX**
**P** - **P**roduces its own polymerase / **P**ustular lesions
**O** - **O**utside the nucleus (Replicates entirely in the cytoplasm)
**X** - e**X**tra large size (Largest DNA viruses)

---

### Classification of Medically Important Poxviruses

| Genus | Species | Reservoir/Host | Human Disease |
| :--- | :--- | :--- | :--- |
| ***Orthopoxvirus*** | [[Smallpox\|Variola virus]] | Humans | [[Smallpox]] (Eradicated) |
| | [[Poxviruses#Vaccinia Virus\|Vaccinia virus]] | Humans / Cattle | Localized skin lesions (Used for smallpox vaccination) |
| | [[Poxviruses#Monkeypox Virus\|Monkeypox virus]] | Rodents, monkeys | Smallpox-like systemic disease (Mpox) |
| | Cowpox virus | Cows | Rare localized skin lesions |
| ***Molluscipoxvirus*** | [[Molluscum Contagiosum\|Molluscum contagiosum virus]] (MCV) | Humans | [[Molluscum contagiosum]] (Benign skin nodules) |
| ***Parapoxvirus*** | [[Pox Virus#Orf Virus\|Orf virus]] | Sheep, goats | Contagious pustular dermatitis |
| | Pseudocowpox virus | Cattle | Milker's nodule |
| ***Yatapoxvirus*** | Tanapox virus | Monkeys | Localized nodular lesions |

---

### Molluscum Contagiosum 

Molluscum contagiosum is a common, obligate human poxvirus infection producing characteristic localized skin lesions.

#### Clinical Manifestations
*   **Appearance:** Presents as pink, pearly, dome-shaped, wart-like papules or nodules (2–5 mm in size). 
*   **Key Feature:** Lesions are classically umbilicated with a characteristic central dimple. 
*   **Distribution:** Can be found anywhere on the body *except* the palms and soles.
*   **Inflammation:** Characterized by a lack of associated inflammation and necrosis.
*   **Transmission:** Spread by direct skin-to-skin contact, fomites, and frequently via sexual contact (producing genital lesions in adults).

#### Laboratory Diagnosis & Treatment
*   **Microscopy:** Cannot be cultivated in tissue culture, eggs, or animals. Diagnosis relies on identifying molluscum bodies (large, eosinophilic intracytoplasmic inclusions) in crushed skin scrapings stained with routine histopathological stains. 
*   **Other Methods:** Electron microscopy and [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) confirm the diagnosis.
*   **Treatment:** Surgical removal via ablation, cryotherapy, or curettage. [[Cidofovir]] has demonstrated some efficacy. Smallpox vaccination does *not* provide cross-protection.

---

### Smallpox (Variola)

Although eradicated naturally globally by 1980 (declared by the [[World Health Organization#World Health Organization|World Health Organization]]), Variola virus remains medically relevant due to its potential use in bioterrorism. 

#### Pathogenesis & Clinical Features
*   **Portal of Entry:** Penetrates via the mucous membranes of the [[upper respiratory tract]], spreads to regional lymph nodes, and causes a massive viremia. 
*   **Rash Evolution:** Systemic toxicity (fever) subsides concurrently with the appearance of a severe maculopapular rash that progresses to vesicles and deep-seated pustules.
*   **Distribution:** Centrifugal distribution (denser on the face and extremities, involving palms and soles). 
*   **Key Distinguishing Feature:** Unlike [[chickenpox]], all smallpox lesions in a given area are at the *same stage* of evolutionary development.

#### Laboratory Diagnosis & Prevention
*   **Direct Detection:** Scrapings from lesions reveal Paschen bodies (intracytoplasmic inclusion bodies).
*   **Culture:** Produces characteristic pocks on the chorioallantoic membrane (CAM) of a chick embryo.
*   **Vaccine:** A highly effective live attenuated vaccine using Vaccinia virus was key to eradication. It is administered via the multiple puncture technique using a bifurcated needle.

---

### Zoonotic Poxvirus Skin Infections

Several animal poxviruses cause accidental, usually localized, zoonotic infections in humans. 

#### Monkeypox
*   **Reservoir:** Primary reservoirs are wild rodents and monkeys in Africa.
*   **Transmission:** Direct contact with infected animals or via human-to-human transmission (respiratory droplets or lesion contact).
*   **Clinical Presentation:** Causes a vesicular rash similar to smallpox but generally milder. Associated with significant lymphadenopathy and systemic illness.
*   **Prevention:** The smallpox vaccine provides protection.

#### Orf Virus
*   **Reservoir:** Sheep and goats.
*   **Clinical Disease:** Causes contagious pustular dermatitis (also called mouth sore). Characterized by localized, painful vesicular/pustular skin lesions on the hands or fingers of animal handlers.

#### Pseudocowpox (Paravaccinia)
*   **Reservoir:** Cattle.
*   **Clinical Disease:** Infects the hands of dairy workers or milk handlers, causing nodular skin lesions referred to as milker's nodule.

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
