---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 534
---

# Cardiac Plexus

The cardiac plexus is a network of converging autonomic nerve fibers responsible for regulating the heartbeat and providing autonomic (both sympathetic and parasympathetic) innervation to the heart. Topographically, the cardiac plexuses are situated at the level of the sternal angle. 

The plexus is anatomically divided into two interconnected parts: the superficial cardiac plexus and the deep cardiac plexus.

### Superficial Cardiac Plexus
*   **Location:** Situated below the [[Arch of aorta]].
*   **Formation:** It is formed by a very specific subset of nerves originating exclusively from the left side. It consists of:
    *   The cardiac branch from the left superior cervical ganglion of the [[Sympathetic trunk]].
    *   The left inferior cervical cardiac branch of the [[Vagus nerve]].

### Deep Cardiac Plexus
*   **Location:** Situated in front of the Bifurcation of trachea, posterior to the arch of the aorta. 
*   **Formation:** It is much larger than the superficial plexus and receives all other cardiac nerves that do not participate in the formation of the superficial cardiac plexus. It consists of two interconnected halves (right and left).

**Components of the Deep Cardiac Plexus**

| Nerve Source | Right Half of Deep Cardiac Plexus | Left Half of Deep Cardiac Plexus |
| :--- | :--- | :--- |
| **Cervical Sympathetic Trunk** | Superior, middle, and inferior cervical cardiac branches of the right sympathetic trunk. | Only the middle and inferior cervical cardiac branches of the left sympathetic trunk. |
| **Thoracic Sympathetic Trunk** | Cardiac branches of T2–T4 ganglia of the right side. | Cardiac branches of T2–T4 ganglia of the left side. |
| **Cervical Vagus Nerve** | Three cervical cardiac branches of the right vagus. | Only the superior cervical cardiac branch of the left vagus. |
| **Thoracic Vagus Nerve** | Thoracic cardiac branch of the right vagus. | Thoracic cardiac branch of the left vagus. |
| **Recurrent Laryngeal Nerve** | Two branches of the right recurrent laryngeal nerve arising from the neck region. | Branches of the left recurrent laryngeal nerve coming from the thoracic region. |

> [!warning] Diagram Alert
> superficial and deep cardiac plexuses with their contributing sympathetic and parasympathetic nerves

### Autonomic Innervation Pathway
*   **Sympathetic Contribution:** Preganglionic sympathetic neurons are located in the lateral horns of the T1–T5 segments of the spinal cord. These fibers pass along the ventral roots to synapse with the ganglia of the sympathetic trunk. Postganglionic fibers form the thoracic branches which intermingle with vagal fibers to form the cardiac plexus. Sympathetic stimulation increases the heart rate and dilates the coronary vessels.
*   **Parasympathetic Contribution:** Derived from the vagus nerve (cranial nerve X) and its recurrent laryngeal branches. Parasympathetic stimulation acts to decrease the heart rate and constrict the coronary vessels.

### Clinical Anatomy: Cardiac Pain and Referred Pain
*   **Myocardial Ischemia:** Cardiac pain is an ischemic pain generally caused by the incomplete obstruction of a Coronary artery.
*   **Pain Referral Pathway:** The axons of pain fibers are conveyed by the sensory sympathetic cardiac nerves, which reach the T1–T5 segments of the spinal cord predominantly through the dorsal root ganglia of the left side. 
*   **Clinical Presentation:** Because these dorsal root ganglia also receive somatic sensory impulses from the medial side of the arm, forearm, and upper part of the front of the chest, the pain is referred to these areas (commonly presenting as agonizing pain radiating down the medial side of the left arm). 

> **Mnemonic for the Superficial Cardiac Plexus Formation:**
> **"Left, Left, and Left Out"** 
> The superficial cardiac plexus is formed by the **Left** superior sympathetic, the **Left** inferior parasympathetic (vagus), and it is **Left Out** of the deep plexus!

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
