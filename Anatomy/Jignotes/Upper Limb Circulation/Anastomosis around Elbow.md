---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 337
---

# Anastomosis around Elbow

### Anastomosis around Elbow Joint

The anastomoses around the [[elbow joint]] form a complex and vital arterial network linking the [[brachial artery]] with the upper ends of the radial artery and ulnar artery. This network primarily supplies the ligaments and bones of the joint and provides a critical collateral circulatory route for the distal upper limb. 

#### Divisions of the Anastomotic Network
The arterial anastomoses can be topographically subdivided into four main territories based on their relationship to the medial and lateral epicondyles of the [[humerus]]. 

> [!warning] Diagram Alert
> schematic drawing showing the brachial artery dividing into radial and ulnar arteries with the descending collateral branches from above meeting the ascending recurrent branches from below around the medial and lateral epicondyles of the humerus

**1. Anastomoses Around the Medial Epicondyle**
This network connects the medial branches of the brachial artery to the ascending recurrent branches of the ulnar artery.

| Location | Descending Artery (From Above) | Ascending Artery (From Below) |
| :--- | :--- | :--- |
| **Anterior to Medial Epicondyle** | Inferior ulnar collateral artery (Supratrochlear artery) | Anterior ulnar recurrent artery |
| **Posterior to Medial Epicondyle** | Superior ulnar collateral artery | Posterior ulnar recurrent artery |

**2. Anastomoses Around the Lateral Epicondyle**
This network connects the descending branches of the [[profunda brachii artery]] (the largest branch of the brachial artery) with the ascending recurrent branches of the radial artery and [[posterior interosseous artery]].

| Location | Descending Artery (From Above) | Ascending Artery (From Below) |
| :--- | :--- | :--- |
| **Anterior to Lateral Epicondyle** | Radial collateral artery (Anterior descending branch) | Radial recurrent artery |
| **Posterior to Lateral Epicondyle** | Middle collateral artery (Posterior descending branch) | Interosseous recurrent artery |

#### Clinical Significance
*   **Robust Collateral Circulation:** The collateral circulation at the elbow is significantly more robust than the collateral circulation at the [[knee joint]].
*   **Protection against Ischemia:** This network may maintain adequate perfusion of the hand and the extensor muscles of the forearm in cases where the brachial artery has been divided or ligated in the lower third of the arm, provided there is no associated fracture or dislocation.
*   **Vascular Compromise:** The collateral circulation will diminish or cease altogether if the [[ulnar nerve]] or [[radial nerve]] is entrapped within a fracture or compressed by a [[haematoma]], which may precipitate severe regional ischemia.
*   **Surgical Grafts:** The superior ulnar collateral artery closely accompanies the ulnar nerve and can be as wide as 1.5 mm at its origin in adults; hence, it is regularly utilized by surgeons as the primary feeding artery for a free vascularized ulnar nerve graft.

#### Easy Mnemonics for Exam Retention
To effortlessly remember which arteries connect on the **Medial Side**:
**"S-P-I-A"**
*   **S**uperior ulnar collateral anastomoses with **P**osterior ulnar recurrent.
*   **I**nferior ulnar collateral anastomoses with **A**nterior ulnar recurrent.

To easily recall the connections on the **Lateral Side**:
**"Rad-Rad Front, Mid-Inter Back"**
*   **Rad**ial collateral and **Rad**ial recurrent anastomose in the **Front** (anterior to the lateral epicondyle).
*   **Mid**dle collateral and **Inter**osseous recurrent anastomose in the **Back** (posterior to the lateral epicondyle).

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
