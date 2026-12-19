---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 204
---

# Hand and foot mouth Disease

### Hand-Foot-and-Mouth Disease (HFMD)

**Hand-foot-and-mouth disease (HFMD)** is a very common, highly contagious enteroviral exanthema that typically occurs in epidemics. It is primarily a disease of childhood but can affect individuals of any age. 

#### Etiology and Epidemiology
*   **Causative Organisms:** The illness is most commonly caused by Coxsackie virus A16 and Enterovirus 71. 
*   **Transmission:** The predominant mode of transmission is via the feco-oral route. 
*   **Age Group:** It most often affects children between 1 and 10 years of age.
*   **Seasonality:** Epidemics are most frequently seen during the summer and autumn months, particularly during periods of early rainfall.
*   **Incubation Period:** The incubation period is typically 3 to 6 days.

#### Clinical Features
The disease usually begins with a brief prodrome, followed by the characteristic development of mucosal and skin lesions. 

*   **Prodromal Symptoms:** Patients typically present with a brief prodrome of [[fever]] and malaise.
*   **Enanthem (Oral Lesions):** 
    *   Initially, vesicles measuring 4–8 mm develop, which quickly rupture to form painful ulcers on a red base. 
    *   These lesions are clinically similar to aphthous ulcers. 
    *   **Common Sites:** Buccal mucosa, [[tongue]], and less frequently the palate and tonsillar pillars.
*   **Exanthem (Skin Lesions):**
    *   Following the oral lesions, a painful vesicular exanthem develops. 
    *   These present as maculopapular rash or 3 mm vesiculopustules with a characteristic gray-white color. 
    *   **Common Sites:** The rash prominently affects the lateral aspects of the hands and feet, palms, soles, buttocks, elbows, and knees. Perioral blisters may also be seen. 

#### Diagnosis
The diagnosis of Hand-foot-and-mouth disease is largely **clinical**, based on the characteristic appearance and distribution of the enanthem and exanthem. 

#### Differential Diagnosis
It is important to differentiate HFMD from other common oral and vesicular conditions. 

| Condition | Key Differentiating Features |
| :--- | :--- |
| **Herpes gingivostomatitis** | The child is usually ill with high fever, and the lesions involve the gingiva (gums) prominently. |
| **Aphthous ulcers** | Patients typically do not have a fever, and there is often a history of chronic or recurrent lesions. Skin lesions are absent. |

#### Complications
HFMD generally runs a benign course. Complications are very rare but can include cardiac complications and neurological complications (particularly associated with Enterovirus 71). 

#### Treatment and Prognosis
*   **Management:** Treatment is entirely **supportive**.
    *   Maintain adequate hydration with oral fluids.
    *   Administer [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] and antipyretics for pain and fever relief.
    *   Hospitalization is only indicated if the child is experiencing severe pain or is unable to maintain oral intake leading to dehydration. 
*   **Prognosis:** The prognosis is excellent. It is a self-limiting condition that resolves without sequelae. The entire course of the illness typically lasts for 7 to 14 days.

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
