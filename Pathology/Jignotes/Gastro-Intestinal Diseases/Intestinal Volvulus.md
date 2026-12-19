---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 586
---

# Intestinal Volvulus

*(Note: Detailed information regarding the specific anatomical variants and clinical presentation of volvulus includes information from outside of the given sources, and you may want to independently verify that information. The provided materials exclusively detail its mechanism as a form of torsion leading to bowel infarction.)*

**Definition**
Intestinal volvulus refers to the twisting or torsion of a loop of bowel around its mesenteric attachment site. This mechanical twisting results in a closed-loop [[Intestinal Obstruction in neonate|intestinal obstruction]] and severely compromises the [[Facial Nerve#Vascular Supply|vascular supply]] to the affected segment, making it a critical surgical emergency.

**Pathogenesis and Hemodynamics**
The primary danger of a volvulus is the development of ischaemia and subsequent [[infarction]].
*   **Mechanical Obstruction:** The twisting creates a closed-loop obstruction, trapping gas and feces, which leads to massive bowel dilation.
*   **Vascular Compromise:** As the mesentery twists, the thin-walled veins are compressed first. This venous occlusion prevents blood outflow, while arterial blood initially continues to pump in. 
*   **Ischaemic Injury:** The continuous arterial pumping against blocked venous drainage leads to severe venous congestion, marked oedema, and ultimately a haemorrhagic infarction.
*   **Tissue Death:** If untreated, the increasing tissue pressure eventually cuts off the arterial supply as well, leading to complete coagulative necrosis, secondary bacterial infection, and [[gangrene]] of the bowel.

> [!warning] Diagram Alert
> Flowchart showing the sequence of events from mesenteric twisting to venous occlusion, arterial compromise, and ultimately hemorrhagic infarction and gangrene

**Morphologic Features of Infarction (Secondary to Volvulus)**
When torsion leads to intestinal infarction, the morphologic changes are characteristic of a haemorrhagic (red) infarct.
*   **Gross Appearance:**
    *   The affected bowel segment becomes dark purple and is markedly congested.
    *   The serosal (peritoneal) surface is frequently coated with a fibrinous exudate.
    *   The bowel wall becomes distinctly thickened, oedematous, and haemorrhagic.
    *   The lumen is dilated and filled with blood and mucus.
    *   Because the primary mechanism is a structural twist cutting off specific vessels, there is a sharp line of demarcation between the infarcted bowel and the adjacent normal intestine.
*   **Microscopic Appearance:**
    *   There is classic coagulative necrosis and ulceration of the mucosa.
    *   Extensive submucosal haemorrhages are present throughout the affected segment.
    *   The muscularis layer is initially less severely affected by the ischaemia but eventually undergoes necrosis.
    *   Subsequent inflammatory cell infiltration and secondary infection rapidly lead to transmural gangrene.

**Common Sites of Involvement**
Volvulus typically occurs in segments of the bowel that have a relatively long, freely mobile mesentery.

| Anatomic Site | Peak Demographic | Primary Underlying Defect | Associated Risk Factors |
| :--- | :--- | :--- | :--- |
| **Sigmoid Colon** | Elderly | Redundant sigmoid colon with a narrow mesenteric base | Chronic constipation, high-fiber diets, neurologic conditions |
| **Cecum** | Young Adults | Incomplete embryologic retroperitoneal fixation of the cecum | Congenital hypermobility of the right colon |
| **Midgut** | Infants/Children | Abnormal rotation during embryogenesis | [[Intestinal malrotation]] |

**Clinical Presentation**
*   Sudden onset of severe, colicky [[Chronic abdominal pain|abdominal pain]].
*   Massive abdominal distension (often asymmetrical).
*   Obstipation (absolute inability to pass stool or flatus).
*   Nausea and bilious or feculent vomiting.
*   Signs of [[peritonitis]] or hypovolaemic shock if bowel perforation or gangrene has occurred.

**Mnemonic for Volvulus Features:**
**TWIST**
*   **T** - **T**orsion of the mesentery
*   **W** - **W**hirlpool sign on imaging (CT scan)
*   **I** - **I**schemia and **I**nfarction risk
*   **S** - **S**igmoid and Cecum (most common sites)
*   **T** - **T**reatment is surgical detorsion or bowel resection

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
