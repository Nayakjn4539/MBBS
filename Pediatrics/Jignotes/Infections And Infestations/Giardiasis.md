---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 238
---

# Giardiasis

### **Etiology and Epidemiology**
*   **Causative Agent:** Giardiasis is an intestinal infection caused by the flagellate protozoon **[[Giardia lamblia]]**. 
*   **Infective Dose:** Even a small number of **Giardia cysts** can be highly infective.
*   **Epidemiology:** It is the most common intestinal parasitic infection worldwide, particularly prevalent in areas with poor sanitation, compromised hygiene, and among institutionalized children. 
*   **Transmission:** Occurs via the feco-oral route, primarily through the consumption of contaminated water or foodstuffs. 
*   **Environmental Resistance:** The cysts are highly resilient; they are resistant to chlorination and ultraviolet radiation, but can be effectively inactivated by boiling.

### **Pathogenesis**
The infection follows a specific life cycle within the human gastrointestinal tract:
1.  **Ingestion:** The host ingests infective **Giardia cysts** via contaminated food or water.
2.  **Excystation:** Once ingested, the cysts release active **trophozoites**.
3.  **Colonization:** The trophozoites selectively colonize the **[[Parts of GI System|duodenum]]** and **jejunum**.
4.  **Adherence and Multiplication:** They attach firmly to the brush border of the intestinal epithelium and multiply rapidly, causing localized tissue damage and malabsorption.
5.  **Encystation:** The trophozoites pass further down into the intestines, where they revert into cysts.
6.  **Excretion:** The cysts are passed in the feces, ready to infect the next host.

> [!warning] Diagram Alert
> life cycle and pathogenesis of giardia lamblia showing cyst ingestion excystation trophozoite colonization in the duodenum and excretion in feces

### **Clinical Features**
The incubation period is typically **1 to 2 weeks**, though it can be longer. The clinical spectrum ranges from asymptomatic shedding to severe chronic disease.

#### **1. Acute Presentation**
*   **Acute diarrhea:** Explosive, watery, and very foul-smelling stools.
*   **Stool Characteristics:** Pale yellow, greasy, and frothy. Importantly, there is **no blood**, **no mucus**, and **no pus cells**.
*   **Associated Symptoms:** Mild fever, nausea, abdominal cramps, flatulence, and significant abdominal distension. 
*   **Reflexes:** Features of an increased gastro-colic reflex (urge to defecate immediately after a meal) may be prominent.

#### **2. Chronic Presentation**
*   **[[Malabsorption syndrome]]:** Chronic giardiasis can mimic malabsorption, leading to significant weight loss, failure to thrive, and chronic nutritional deficiencies.
*   **Intermittent Symptoms:** Children may experience intermittent bouts of diarrhea alternating with constipation, chronic abdominal pain, and persistent flatulence.

### **Diagnosis**
*   **[[Viral Gastroenteritis#Stool Examination|Stool examination]]:** Demonstration of **Giardia cysts** or motile **trophozoites** in the stool confirms the diagnosis. 
    *   *Clinical Tip:* A fresh stool sample (examined within 1 hour of passage) yields the highest positive results for motile trophozoites. 
    *   Since shedding can be intermittent, repeating the stool examination (at least 3 samples on different days) significantly increases the diagnostic yield.
*   **Invasive Testing:** In challenging or chronic cases where stool tests are repeatedly negative, **duodenal aspirates** or an upper gastrointestinal biopsy can be utilized to directly visualize the trophozoites attached to the mucosa.

### **Treatment and Management**
Prompt anti-protozoal therapy is highly effective. 

| Drug Name | Dosage and Administration | Remarks |
| :--- | :--- | :--- |
| **[[Metronidazole]]** | 30–40 mg/kg/day divided tid for 7–10 days (or 10 mg/kg/day q 8 hr for 10 days) | The traditional drug of choice. |
| **[[Albendazole]]** | 10 mg/kg/day PO for 5 days | Safe and highly effective; offers the added benefit of treating concurrent mixed helminthic infections. |
| **[[Tinidazole]]** | 50 mg/kg PO as a single dose | Excellent for compliance due to single-dose administration. |
| **Alternative Agents** | **Furazolidone**, **Quinacrine** | Used in refractory cases or if first-line drugs are unavailable. |

*(Note: Appropriate fluid and electrolyte replacement should be initiated alongside antimicrobial therapy if the child presents with clinical dehydration.)*

### **Mnemonic for Giardiasis**
**GIARDIA**
**G** - **Greasy**, foul-smelling stools (no blood/mucus)
**I** - **Intestinal** malabsorption (chronic phase)
**A** - **Albendazole** / Antimicrobials (Metronidazole, Tinidazole) for treatment
**R** - **Resistant** to chlorination and UV light (requires boiling)
**D** - **Duodenum** and jejunum are the primary sites of colonization
**I** - **Ingestion** of cysts (infective stage)
**A** - **Aspirate** (duodenal) can be used for diagnosis if stool is negative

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
