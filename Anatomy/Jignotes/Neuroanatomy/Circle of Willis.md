---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1003
---
# Circle of Willis

### Circle of Willis (Circulus Arteriosus Cerebri)

#### Location and Features
The Circle of Willis is a hexagonal arterial anastomotic ring situated at the base of the brain. It lies specifically within the subarachnoid space, occupying the interpeduncular fossa (interpeduncular cistern). It is the most vital vascular anastomosis in the body, providing a collateral pathway for blood flow to the brain if one of the major supplying arteries is compromised.

> [!warning] Diagram Alert
> hexagonal arterial ring at the base of the brain showing the formation of the circle of willis

#### Formation and Components
The Circle of Willis is formed by the anastomosis of the two internal carotid arterial systems and the vertebrobasilar system. 

The vascular ring is formed by the following arteries:
*   **Anteriorly:** The single **anterior communicating artery**, which connects the two anterior cerebral arteries.
*   **Anterolaterally:** The **anterior cerebral arteries** and the terminal portions of the **[[internal carotid artery]]** (ICA).
*   **Posterolaterally:** The **posterior communicating arteries** (branches of the internal carotid), which link the internal carotid system to the posterior cerebral arteries.
*   **Posteriorly:** The two **posterior cerebral arteries**, which are the terminal branches of the **[[basilar artery]]**.

*Note: Although the middle cerebral artery (MCA) is the largest terminal branch of the internal carotid artery, it is **not** a part of the Circle of Willis.*

| Component | Origin | Position in the Circle |
| :--- | :--- | :--- |
| **Anterior Communicating Artery** | Connects the two Anterior Cerebral Arteries | Anterior |
| **Anterior Cerebral Artery** | Terminal branch of Internal Carotid Artery | Anterolateral |
| **Internal Carotid Artery** | Common Carotid Artery | Lateral (Terminal segment) |
| **Posterior Communicating Artery** | Internal Carotid Artery | Posterolateral |
| **Posterior Cerebral Artery** | Terminal branch of Basilar Artery | Posterior |

#### Major Branches of the Circle
The arteries that make up the Circle of Willis give off numerous branches that supply the brain tissue:
1.  **Central (Ganglionic or Perforating) Branches:** These are long, thin, numerous end-arteries that penetrate the base of the brain. They supply deeper, vital structures such as the internal capsule, corpus striatum, and basal ganglia. Because they are terminal end-arteries, their occlusion leads to localized cerebral infarctions.
2.  **Choroidal Branches:** These branches supply the choroid plexuses of the ventricles (where cerebrospinal fluid is produced).
3.  **Cortical Branches:** These supply the superficial cerebral cortex.

#### Clinical Anatomy
*   **Aneurysms:** A **berry aneurysm** is a localized dilation of an artery that frequently arises at the bifurcation points in and around the Circle of Willis. The most common sites include the anterior communicating artery, posterior communicating artery, and the distal end of the basilar artery. 
*   **Subarachnoid Hemorrhage:** Hypertension or congenital vessel wall weakness can lead to the rupture of an aneurysm located on the Circle of Willis. This results in a **[[subarachnoid hemorrhage]]** because the circle is located directly within the subarachnoid space. Patients classically present with an abrupt, excruciating "thunderclap" headache, neck stiffness, and vomiting.
*   **Atherosclerosis:** Atheromatous plaques tend to concentrate where the main cerebral arteries divide or undergo an abrupt change in course, heavily impacting the structural integrity of the vessels making up the circle.

#### Mnemonic for the Circle of Willis
To remember the main arteries forming the Circle of Willis, use:
**"A**ll **A**natomists **I**n **P**aris **P**refer **B**rains**"**
*   **A**nterior communicating
*   **A**nterior cerebral
*   **I**nternal carotid
*   **P**osterior communicating
*   **P**osterior cerebral
*   **B**asilar (gives off the posterior cerebral)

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
