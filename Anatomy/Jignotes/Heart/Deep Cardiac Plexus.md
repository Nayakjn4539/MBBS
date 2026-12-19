---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 536
---

# Deep Cardiac Plexus

**Location and Relations**
The Deep cardiac plexus is a major network of autonomic nerves supplying the heart, situated in the middle mediastinum. Its specific anatomical relations are as follows:
*   **Anterior to:** The bifurcation of the [[trachea]].
*   **Posterior to:** The [[arch of aorta]].
*   **Superior to:** The division of the [[pulmonary trunk]].

> [!warning] Diagram Alert
> anatomical location and branches forming the deep cardiac plexus in relation to the trachea and aortic arch

**Formation and Composition**
The deep cardiac plexus is formed by both sympathetic and parasympathetic (vagal) fibers. It receives contributions from almost all the cardiac branches of the cervical and upper thoracic sympathetic ganglia, as well as the vagus and recurrent laryngeal nerves. 

*Crucial Rule:* It receives **all** cardiac nerve branches **except** the two that form the superficial cardiac plexus (the cardiac branch of the left superior cervical sympathetic ganglion and the inferior cervical cardiac branch of the left vagus nerve).

The plexus is structurally divided into two interconnected halves (right and left):

**Detailed Nerve Contributions**

| Nerve Source | Right Half of Deep Cardiac Plexus | Left Half of Deep Cardiac Plexus |
| :--- | :--- | :--- |
| **Cervical Sympathetic Trunk** | Superior, middle, and inferior cervical cardiac branches of the right sympathetic trunk | Only middle and inferior cervical cardiac branches of the left sympathetic trunk |
| **Thoracic Sympathetic Trunk** | Cardiac branches of T2–T4 ganglia of the right side | Cardiac branches of T2–T4 ganglia of the left side |
| **Cervical Vagus Nerve** | Superior and inferior cervical cardiac branches of the right vagus | Only the superior cervical cardiac branch of the left vagus |
| **Thoracic Vagus Nerve** | Thoracic cardiac branch of the right vagus | Thoracic cardiac branch of the left vagus |
| **Recurrent Laryngeal Nerve** | Two branches arising from the right recurrent laryngeal nerve in the neck region | Branches from the left recurrent laryngeal nerve arising in the thoracic region |

**Mnemonic to remember the exclusions!**
To easily deduce the branches of the deep cardiac plexus, remember the only two branches that bypass it to form the superficial cardiac plexus using the mnemonic **"Left Super-Symp, Left Inferior-Vagus"**:
*   **Left Super**ior cervical cardiac branch of the **Symp**athetic trunk.
*   **Left Inferior** cervical cardiac branch of the **Vagus** nerve.
*(Remember: Every other cardiac branch from the neck and upper thorax joins the Deep Cardiac Plexus!)*

**Distribution and Extensions**
From the deep cardiac plexus, the mixed autonomic fibers descend to form secondary plexuses that directly innervate the target tissues of the heart:
*   **Right and Left Coronary Plexuses:** Accompany the coronary arteries to supply the ventricular myocardium and blood vessels.
*   **Atrial Plexuses:** Supply the atrial walls and the conduction system of the heart.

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
