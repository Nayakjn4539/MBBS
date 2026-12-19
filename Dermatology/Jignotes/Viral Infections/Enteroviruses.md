---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 86
---

# Enteroviruses

### Enterovirus Infections: Hand-Foot-and-Mouth Disease and [[Enteroviruses#Herpangina|Herpangina]]

Enteroviruses are small, single-stranded RNA viruses that cause a variety of systemic and mucocutaneous diseases. Two major clinical syndromes presenting with distinct mucosal and/or cutaneous manifestations are Hand-Foot-and-Mouth Disease (HFMD) and Herpangina. 

---

### Hand-Foot-and-Mouth Disease (HFMD)

**Etiology**
*   Caused primarily by **Coxsackievirus A16**.
*   Other implicated viruses include Coxsackievirus A6, various other Coxsackie A and B viruses, and **Enterovirus 71**.

**Epidemiology**
*   Primarily affects children between the ages of 2 and 10 years. 
*   Exposed adults can also contract and develop the disease.

**Clinical Features**
*   **Prodrome:** Often presents initially with a low-grade [[fever]] and a sore mouth.
*   **Oral Lesions (Enanthem):** Occur in 90% of patients. 
    *   Present as small (4–8 mm), rapidly ulcerating vesicles surrounded by a red areola.
    *   Favor the **anterior** [[oral cavity]], including the buccal mucosa, [[tongue]], soft palate, and gingiva.
*   **Cutaneous Lesions (Exanthem):**
    *   Begin as asymptomatic red papules that rapidly evolve into small, gray, 3–7 mm vesicles surrounded by a red halo.
    *   The vesicles are often oval, linear, or crescentic, characteristically running parallel to the skin lines on the fingers and toes.
    *   They are sparsely distributed on the dorsa of the digits but are more frequent on the palms and soles.
    *   In diaper-wearing infants, erythematous papules, edematous papules, and vesicles can heavily involve the buttocks and genital area.

**Pathology and Diagnosis**
*   **Histopathology:** Displays an intraepidermal blister resulting from vacuolar and reticular degeneration of [[keratinocytes]].
*   *Key Negative Finding:* Unlike herpesvirus infections, HFMD biopsies show an **absence** of [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] and multinucleated giant cells.
*   The virus can be actively recovered from the skin vesicles.

**Complications**
*   Infections caused by **Enterovirus 71** can be associated with severe outbreaks involving central nervous system disease (CNS disease). 
*   In severe outbreaks (e.g., the Taiwanese Enterovirus 71 outbreak), 80% of patients with CNS disease exhibited the classic skin lesions of HFMD.
*   HFMD caused by Coxsackievirus A16 or A6 is rarely associated with CNS disease.

**Treatment**
*   The disease is generally mild and self-limiting; it usually requires no specific treatment.

---

### Herpangina

**Etiology**
*   Caused primarily by **Coxsackievirus A1-A10** (specifically A8 and A10) and **Enterovirus 71**.
*   *Variant:* Coxsackievirus A10 is responsible for acute lymphonodular pharyngitis, a variant of herpangina characterized by discrete yellow-white papules.

**Clinical Features**
*   **Prodrome:** Characterized by an abrupt onset of high-grade fever.
*   **Oral Lesions (Enanthem):** 
    *   Manifests as painful, papulovesicular lesions and ulcerations.
    *   Exclusively targets the **posterior oropharynx**.
*   **Cutaneous Lesions:** Conspicuously **absent** (no skin lesions).

**Differential Diagnosis**
*   Must be differentiated from primary herpetic gingivostomatitis and aphthosis by its strict localization to the posterior oropharynx and the isolation of an enterovirus.
*   Distinguished from HFMD by the lack of extraoral skin lesions and its posterior (rather than anterior) oral distribution.

---

### Comparison Summary

| Feature | Hand-Foot-and-Mouth Disease | Herpangina |
| :--- | :--- | :--- |
| **Primary Agents** | Coxsackievirus A16, Enterovirus 71 | Coxsackievirus A1-A10, Enterovirus 71 |
| **Fever** | Low-grade | High-grade |
| **Location of Oral Lesions** | Anterior oral cavity (buccal mucosa, tongue, gingiva) | Posterior oropharynx |
| **Skin Lesions** | Present (palms, soles, buttocks) | Absent |
| **Pain Level** | Mild/Asymptomatic (skin) | Highly painful (throat) |

> [!warning] Diagram Alert
> A facial cross-section illustrating the anatomical distribution of oral lesions: HFMD targeting the anterior oral cavity (tongue, buccal mucosa) versus Herpangina strictly targeting the posterior oropharynx (soft palate, tonsillar pillars, uvula)

---

### Mnemonics for Exam Prep

**For HFMD:** 
Think of the abbreviation **HFMD** to remember where the lesions go:
*   **H**ands (palms)
*   **F**eet (soles)
*   **M**outh (Anterior)
*   **D**iaper area (buttocks)

**For Herpangina:**
Remember **REAR-PANGINA**:
*   **R**ear of the mouth (posterior oropharynx)
*   **E**xtremely high fever
*   **A**bsolutely no skin rash
*   **R**eally painful to swallow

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
