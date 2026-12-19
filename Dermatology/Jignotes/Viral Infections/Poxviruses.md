---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 81
---

# Poxviruses

### Poxviruses Overview

Poxviruses are the largest known Oncogenic DNA Virus (high molecular weight). They are unique among DNA viruses because they replicate entirely within the [[cytoplasm]] of the host cell. Humans serve as the primary host for only two poxviruses: the molluscum contagiosum virus and the now-eradicated variola virus ([[smallpox]]). Other poxviruses are primarily zoonoses (animal infections) that accidentally infect humans. 

**Major Genera Affecting Humans:**
*   **Orthopoxviruses**: Vaccinia, [[Human Monkeypox\|Monkeypox]], Cowpox, Buffalopox, Camelpox.
*   **Parapoxviruses**: [[Pox Virus#Orf Virus|Orf virus]] (sheep/goats), Bovine papular stomatitis virus, Pseudocowpox virus (milker's nodules).
*   **Yatapoxviruses**: Tanapox virus.

---

### Vaccinia Virus

Vaccinia virus is an Orthopoxvirus closely related to the horsepoxvirus. It is famous for its use as the live agent in the smallpox vaccine. 

#### Normal Vaccination Response
Inoculation is performed into the [[epidermis]] and upper dermis using a multiple puncture technique. The normal progression of a "take" (major reaction) is highly predictable:
*   **Days 3–5**: Papule formation.
*   **Days 5–8**: Evolves into a vesicle.
*   **Days 8–10**: Reaches maximum size as a pathognomonic umbilicated pustule.
*   **Days 14–21**: Dries from the center outward, forming a scab that separates to leave a pitted scar.
*   **Robust Take**: A large plaque of erythema and induration (>10 cm) occurring in ~10% of primary vaccinees; peaks at days 8–10 and resolves spontaneously within 72 hours. 

#### Complications of Vaccinia
Because the vaccine contains a live virus, complications can arise, especially in immunocompromised individuals or those with disrupted skin barriers.
*   **Autoinoculation**: Most common complication (~1 in 1,000). Transfer of the virus via hands or fomites to other sites (face, eyes, groin). Ocular involvement requires immediate ophthalmologic evaluation.
*   **Eczema Vaccinatum**: Severe, potentially fatal dissemination of the virus in patients with [[atopic dermatitis]] or other impaired skin barrier diseases. 
*   **Generalized Vaccinia**: Occurs 6–9 days post-vaccination. Papulovesicles progress to pustules systemically. Self-limited in the immunocompetent but requires vaccinia immune globulin (VIGIV) in immunocompromised hosts.
*   **Benign Hypersensitivity Reactions**: Exanthematous, urticarial, or [[erythema multiforme]]-like eruptions appearing around the second week. Distinguished from generalized vaccinia by prominent erythema, lack of pustules, and negative viral tests.
*   **Secondary Neoplasms**: [[Malignant melanoma]], [[basal cell carcinoma]] (BCC), and [[squamous cell carcinoma]] (SCC), as well as benign lesions like dermatofibromas, can rarely arise within old vaccination scars.

---

### Monkeypox Virus

Monkeypox is a sporadic zoonosis caused by an Orthopoxvirus endemic to the tropical rainforests of central and western Africa.

#### Epidemiology & Transmission
*   **Reservoir**: Wild African rodents and monkeys.
*   **Transmission**: Direct contact with infected animals, bites, scratches, or contact with infected humans/fomites. (e.g., U.S. outbreak linked to prairie dogs housed with African rodents).

#### Clinical Features
*   **Incubation Period**: 10–14 days.
*   **Prodrome**: High [[fever]], sweats, chills, headache, and **lymphadenopathy**. 
    *   *Clinical Pearl:* The presence of profound lymphadenopathy (in up to 90% of cases) is the key clinical feature that distinguishes monkeypox from smallpox.
*   **Cutaneous Eruption**: Appears 2 days post-prodrome. Small 2–5 mm papules spread centrifugally. 
*   **Evolution**: Progresses from papules $\rightarrow$ vesicles $\rightarrow$ pustules $\rightarrow$ hemorrhagic crusts over 14–21 days. The eruption is largely monomorphic but more pleomorphic than smallpox.
*   **Complications**: Severe forms can cause [[Rabies|encephalitis]], pneumonitis, and oropharyngeal lesions.

> [!warning] Diagram Alert
> Flowchart comparing clinical presentation and rash evolution of Monkeypox vs. Smallpox, highlighting the presence of lymphadenopathy uniquely in Monkeypox.

---

### Cowpox Virus

Cowpox is a geographically restricted Orthopoxvirus found primarily in the UK, Europe, Russia, and adjacent states. 
*   **Host/Vector**: Though named "cowpox," rodents are the natural reservoir, and it is frequently transmitted to humans via domestic cats or directly from cattle. 
*   **Clinical Presentation**: Typically presents as a localized, painful, inflamed nodule or vesicle on the hands/arms, accompanied by severe local [[lymphadenitis]], fever, and malaise. Symptoms are generally more severe than orf. 

---

### Orf Virus (Ecthyma Contagiosum)

Orf is an occupational zoonosis caused by a Parapoxvirus. It is part of the "farmyard pox" group alongside milker's nodules (bovine-associated parapoxvirus).

#### Epidemiology
*   **Host**: Endemic in sheep and goats.
*   **Transmission**: Direct contact with infected animals, commonly affecting the hands and fingers of farmers, veterinarians, and butchers.

#### Clinical Evolution
Lesions are usually solitary, ~1 cm in diameter (giant lesions in immunocompromised hosts), and undergo a highly characteristic 6-stage evolution over ~6 weeks:

> **Mnemonic for the 6 Stages of Orf:**
> **M**any **T**argets **W**eep **R**ed **P**apillary **C**rusts
> 1. **M**aculopapular: Erythematous papule.
> 2. **T**argetoid: Develops a red center, white middle ring, and red periphery.
> 3. **W**eeping (Acute): Exudative, acute phase.
> 4. **R**egenerative: Develops black dots on the surface.
> 5. **P**apillomatous: Becomes verrucous/bumpy.
> 6. **C**rusting: Flattens to form a dry crust and heals with minimal scarring.

#### Diagnosis & Treatment
*   **Diagnosis**: Usually clinical based on occupational history. Electron microscopy can confirm the parapoxvirus morphology. Routine histopathology confirms the diagnosis if needed.
*   **Treatment**: Self-limited. Supportive care is standard. Refractory or giant lesions may respond to topical [[cidofovir]], imiquimod, or shave excision.
*   **Complications**: A reactive erythema multiforme-like eruption occurs in ~5% of patients.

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
