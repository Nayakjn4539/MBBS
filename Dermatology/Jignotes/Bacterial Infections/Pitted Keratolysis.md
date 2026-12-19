---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 56
---

# Pitted Keratolysis

**Overview**
Pitted keratolysis is a superficial bacterial skin infection primarily affecting the stratum corneum of the soles and occasionally the palms. It is characterized by discrete, crater-like depressions and is often associated with malodor and excessive sweating.

---

#### **Etiology and Pathogenesis**
*   **Causative Organisms:** The most common organism implicated is **Kytococcus sedentarius** (formerly known as *Micrococcus sedentarius*). Other bacteria like *Corynebacterium species* may also be involved. 
*   **Mechanism:** The bacteria produce two highly active **[[serine proteases]]** that degrade the [[Keratinocytes|keratin]] of the stratum corneum, resulting in the characteristic keratolytic pits.
*   **Predisposing Factors:** It is strongly associated with **[[hyperhidrosis]]** (excessive sweating) and prolonged occlusion of the feet (e.g., wearing heavy boots).

---

#### **Clinical Features**
*   **Morphology:** Presents as multiple, discrete, punctate depressions (pits). 
*   **Site of Predilection:** Primarily affects the soles, specifically the weight-bearing areas (heels, ball of the foot) and the toe web spaces.
*   **Associated Symptoms:** The lesions themselves are usually asymptomatic, but the condition is frequently accompanied by a notable foul odor (bromhidrosis) due to bacterial overgrowth and keratin breakdown.
*   **Diagnosis:** Clinical diagnosis is usually straightforward based on its unique appearance. 

> [!warning] Diagram Alert
> illustration of the plantar surface of the foot highlighting multiple punched-out, crater-like pits on weight-bearing areas like the heel and metatarsal heads

---

#### **Histopathology**
A skin biopsy is rarely needed due to the classic clinical presentation, but if performed, the findings are highly specific:
*   Presence of **keratin pits** confined to the stratum corneum.
*   The pits are visibly lined by small **cocci** and **filamentous bacteria**.

---

#### **Treatment and Management**
The goal of treatment is to eradicate the bacterial overgrowth and control the underlying moisture that allows the bacteria to thrive.

| **Treatment Modality** | **Specific Agents / Interventions** | **Mechanism / Notes** |
| :--- | :--- | :--- |
| **Topical Antibiotics** | [[Erythromycin]] or [[Clindamycin]] | Curative; directly targets the causative bacteria. |
| **Topical Antifungals** | Miconazole cream or Clotrimazole cream | Effective alternatives for clearance. |
| **Keratolytics / Antiseptics** | Whitfield ointment <br> 5% Benzoyl peroxide gel | Whitfield ointment (6% salicylic acid and 12% [[benzoic acid]]) provides an acidic environment hostile to bacterial growth while promoting exfoliation. |
| **Moisture Control** | 10–20% Aluminum chloride solution | Applied topically to reduce sweating. |
| **Advanced Therapy** | [[Botulinum toxin]] injections | Considered highly beneficial if there is severe, refractory, associated hyperhidrosis. |

---

#### **Mnemonic for Pitted Keratolysis**
**"PITTED"**
*   **P**roteases (serine) degrade keratin
*   **I**nfection by *Kytococcus sedentarius*
*   **T**opical erythromycin/clindamycin are curative
*   **T**oe webs and soles are primary sites
*   **E**xcessive sweat (hyperhidrosis) is the main trigger
*   **D**epressions (punctate pits) define the morphology

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
