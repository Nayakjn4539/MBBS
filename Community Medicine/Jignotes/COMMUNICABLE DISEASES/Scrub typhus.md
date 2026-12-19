---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 126
---


# **SCRUB TYPHUS (Tsutsugamushi Fever)**

**Scrub Typhus**, also known as **Tsutsugamushi fever**, is a zoonotic rickettsial disease caused by *Rickettsia tsutsugamushi* (now reclassified as *Orientia tsutsugamushi*). It is widely distributed in South East Asia, including India.

### **1. Epidemiological Determinants**

*   **Agent:** Rickettsia tsutsugamushi (Orientia tsutsugamushi).
    *   It is an obligate intracellular parasite.
*   **Vector:** **Trombiculid Mite** (Chigger).
    *   Important species: *Leptotrombidium deliense* and *L. akamushi*.
    *   **Crucial Exam Point:** The **Larva** (Chigger) is the *only* parasitic stage that bites vertebrates. The nymph and adult stages are free-living in the soil and feed on vegetation.
*   **Reservoir:**
    *   **Primary Reservoir:** Trombiculid mites. The infection is maintained in nature through **transovarial transmission** (from female mite to eggs).
    *   **Secondary Reservoir:** Small mammals like field mice, rats, and shrews.
*   **Host:** Man is an **accidental** and dead-end host.

### **2. Mode of Transmission**

*   **Bite of infected Larval Mite (Chigger)**.
*   Transmission cycle: Mite $\rightarrow$ Rat/Mouse $\rightarrow$ Mite.
*   There is **NO** person-to-person transmission.

> [!warning] Diagram Alert
> Lifecycle of Trombiculid mite showing transovarial transmission and larval stage biting humans

### **3. Clinical Features**

*   **Incubation Period:** Usually **10–12 days** (range 6–21 days).
*   **Onset:** Acute onset with chills, high grade fever ($104^{\circ}-105^{\circ}$F), and severe headache.
*   **Specific Signs:**
    1.  **Eschar (The Black Scab):** A punched-out ulcer covered with a blackened scab at the site of the mite bite. It is the most characteristic feature.
    2.  **Rash:** A macular rash appears around the **5th day** of illness.
    3.  **Lymphadenopathy:** Generalized lymphadenopathy is common.

**Mnemonic for Clinical Features:** **"S-C-R-U-B"**
*   **S** - **S**wellings (Lymphadenopathy)
*   **C** - **C**higger bite
*   **R** - **R**ash (Macular)
*   **U** - **U**lcer (Eschar) - *Hallmark!*
*   **B** - **B**ad Headache & Fever

### **4. Laboratory Diagnosis**

| Test | Details |
| :--- | :--- |
| **Serology** | **Weil-Felix Reaction**: Strongly positive with Proteus strain **OXK**. <br> *Note: It is unreliable in 50% of cases but historically significant*. |
| **Isolation** | Inoculation of patient's blood into mice to isolate the organism. |
| **Newer Methods** | ELISA, Immunofluorescence, PCR. |

**Clinical Relevance:**
The **Weil-Felix reaction** uses different Proteus antigens for different Rickettsial diseases. Remember **"OXK is OK for Scrub"**.
*   Epidemic/Endemic Typhus: OX-19
*   Scrub Typhus: **OX-K**.

### **5. Treatment**

*   **Drug of Choice:** [[Antibacterials that Cause misreading of m-RNA|Tetracycline]] or **[[Doxycycline]]**.
*   *Note:* With proper therapy, mortality is practically nil.
*   **Sulfonamides** are contraindicated as they enhance rickettsial growth.

### **6. Prevention and Control**

There is **no effective vaccine** available at present. Control relies on:

1.  **Vector Control:**
    *   Clearing vegetation/scrub where rats and mice live.
    *   Application of insecticides like **Lindane** or **Chlordane** to the ground.
2.  **Personal Prophylaxis:**
    *   Impregnating clothes/blankets with miticidal chemicals like **Benzyl benzoate**.
    *   Application of mite repellents like **Diethyltoluamide ([[Insect Repellants|DEET]])** to exposed skin.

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
