---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 545
---

# Acrodermatitis Enteropathica

**Definition and Etiology**
*   Acrodermatitis enteropathica is a rare, autosomal recessive disorder characterized by profound zinc deficiency.
*   **Pathogenesis:** The condition is caused by severely impaired [[Phosphorus#Intestinal Absorption|intestinal absorption]] of zinc due to a genetic mutation in the intestinal zinc transporter protein known as ZIP4.
*   *Note:* Secondary or acquired zinc deficiency can mimic this condition perfectly and is often associated with severe [[Immunization during illness#Malnutrition|malnutrition]], prolonged total parenteral nutrition (TPN) lacking trace elements, or excessive zinc loss from chronic [[Epidemiology & control of acute diarrheal disease|diarrhea]].

**Clinical Features**
The clinical manifestations typically begin in early infancy, very often shortly after weaning the infant from breast milk. 

*   **Cutaneous Manifestations (Dermatitis):**
    *   Lesions typically begin as vesicobullous, dry, scaly, or eczematous skin eruptions. 
    *   They progress to form sharply demarcated, erythematous, crusted plaques with fissured margins.
    *   **Classic Distribution:** The rash has a highly characteristic predilection for periorificial areas (around the mouth, nose, and [[perineum]]/nappy area), the buttocks, and acral areas (hands and feet).
*   **Gastrointestinal Symptoms:** Recurrent or chronic diarrhea is a hallmark feature.
*   **Hair and Nail Manifestations:** Diffuse or localized [[Alopecia Areata|alopecia]] (loss of hair).
*   **Systemic and Neurological Features:**
    *   Marked growth retardation and [[failure to thrive]].
    *   Extreme irritability, apathy, and mood changes.
    *   Ocular abnormalities including [[conjunctivitis]], [[blepharitis]], and photophobia.
    *   Other findings: Stomatitis, loss of taste sensation, and severely delayed [[Wound Healing and Tissue repair|wound healing]].

> [!warning] Diagram Alert
> Illustration of an infant showing the classic periorificial and acral distribution of erythematous, crusted plaques in acrodermatitis enteropathica

**Diagnosis**
*   The diagnosis is primarily suspected based on the classic clinical presentation, distribution of the rash, and dietary history.
*   **Laboratory Confirmation:** Confirmed by demonstrating drastically reduced plasma zinc levels or low zinc levels in hair samples. 

**Treatment and Management**
*   **Drug of Choice:** Lifelong oral zinc therapy is the cornerstone of management.
*   **Dosage:** Elemental zinc administered at a dose of **2–3 mg/kg/day**.
*   **Prognosis:** Initiation of adequate [[National Diarrhoeal Disease Control Programme#Zinc Supplementation|zinc supplementation]] results in a dramatic and rapid resolution of clinical symptoms along with subsequent catch-up growth.

**Mnemonic**
To remember the classic presentation of Acrodermatitis enteropathica, remember the **"A to Z"** and the **3 D's** of Zinc deficiency:
*   **A**lopecia 
*   **to**
*   **Z**inc deficiency (ZIP4 mutation)
*   **D**ermatitis (Periorificial and acral)
*   **D**iarrhea
*   **D**epressed mood/Dysphoria (Irritability)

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
