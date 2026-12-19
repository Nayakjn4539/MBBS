---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 424
---
# Atypical Ribs

### Classification of Ribs
Based on morphological features, the twelve pairs of [[ribs]] forming the thoracic cage are classified into typical and atypical ribs:
*   **Typical Ribs:** 3rd to 9th ribs.
*   **Atypical Ribs:** 1st, 2nd, 10th, 11th, and 12th ribs. These possess unique anatomical features that distinguish them from the standard structure of a typical rib.

---

### The First Rib (1st Rib)
The [[first rib]] is the most highly modified and clinically significant of the atypical ribs.

#### Identifying Characteristics
*   It is the shortest, broadest, and most acutely curved rib in the thoracic skeleton.
*   It is flattened from above downwards, presenting superior and inferior surfaces (unlike typical ribs which have inner and outer surfaces).
*   **Lack of typical features:** The shaft is *not* twisted and completely lacks a costal groove.

#### Anatomical Features
*   **Anterior End:** Larger and thicker than other ribs. It is continuous with the first costal cartilage, which connects directly to the manubrium of the [[sternum]].
*   **Posterior End:** 
    *   **Head:** Small and rounded. Unlike typical ribs which have two demifacets, the head of the first rib bears a single articular facet that articulates entirely with the body of the first thoracic vertebra (T1).
    *   **Neck:** Rounded, directed laterally and upwards.

#### Superior Surface of the Shaft 
The superior surface of the first rib is marked by important grooves and bony prominences:
*   **Scalene tubercle:** A prominent tubercle located on the inner/medial border of the rib.
*   **Groove for the [[subclavian vein]]:** Situated just *anterior* to the scalene tubercle.
*   **Groove for the subclavian artery:** Situated just *posterior* to the scalene tubercle.

> [!warning] Diagram Alert
> A superior view of the first rib demonstrating the scalene tubercle, the anterior groove for the subclavian vein, and the posterior groove for the subclavian artery

#### Muscular and Fascial Attachments
*   **[[Scalenus anterior]] muscle:** Attaches directly to the scalene tubercle.
*   **[[Scalenus medius]] muscle:** Inserts on the superior surface, immediately posterior to the groove for the subclavian artery.
*   **[[Serratus anterior]] muscle:** The first digitation originates from the lateral border.
*   **[[Sibson's fascia]] (Suprapleural membrane):** Attaches along the inner (medial) border of the first rib.

#### Relations of the Neck of the First Rib
The structures crossing the neck of the first rib are clinically critical. From **medial to lateral**, they are:
1.  **[[Sympathetic trunk]]**
2.  **First posterior intercostal vein**
3.  **Superior intercostal artery**
4.  **First thoracic nerve** (T1 ventral ramus contributing to the brachial plexus)

> **Mnemonic:** To remember the structures on the neck of the 1st rib from medial to lateral, use **"Sympathetic chain and VAN"**:
> **S**ympathetic trunk, **V**ein (1st posterior intercostal), **A**rtery (Superior intercostal), **N**erve (1st thoracic).

---

### The Second Rib (2nd Rib)
While structurally similar to typical ribs in having a twisted shaft, the [[second rib]] is considered atypical primarily because:
*   Its length is approximately twice that of the first rib.
*   Its shaft is not as vertically oriented as the typical ribs, sharing some flattening characteristic of the first rib.
*   It features a prominent rough tuberosity on its outer surface for the origin of the serratus anterior muscle. 

---

### The Tenth, Eleventh, and Twelfth Ribs
These lower ribs are modified mainly at their vertebral and sternal extremities.

#### The Tenth Rib (10th Rib)
*   It articulates exclusively with the tenth thoracic vertebra (T10), so its head bears only a single complete articular facet instead of two demifacets.

#### The Eleventh and Twelfth Ribs (Floating Ribs)
*   **Anterior Extremities:** These are the floating ribs (or vertebral ribs). Their anterior ends are pointed and free, ending in small cartilaginous tips that do not articulate with the sternum or the costal margin.
*   **Posterior Extremities:** Like the 1st and 10th ribs, their heads have only a single complete articular facet for articulation with their respective single vertebral bodies (T11 and T12).
*   **Missing Features:** They completely lack a neck and a tubercle (hence, they do not form costotransverse joints). The 12th rib also lacks an angle and a costal groove.

---

### Summary Table of Atypical Rib Features

| Rib | Head Articulation | Neck & Tubercle | Costal Groove | Special Features |
| :--- | :--- | :--- | :--- | :--- |
| **1st** | Single facet (for T1) | Present | Absent | Flattened superior/inferiorly; scalene tubercle; grooves for subclavian vessels. |
| **2nd** | Two demifacets (T1, T2) | Present | Present | Prominent tuberosity for serratus anterior. |
| **10th** | Single facet (for T10) | Present | Present | Articulates with only one vertebra. |
| **11th** | Single facet (for T11) | Absent | Slight/Absent | Floating rib; pointed anterior end. |
| **12th** | Single facet (for T12) | Absent | Absent | Floating rib; no angle; pointed anterior end. |

---

### Clinical Anatomy: Cervical Rib
*   **Definition:** A cervical rib is an anomalous extra rib arising from the transverse process of the seventh cervical vertebra (C7). It occurs in approximately 0.5% to 1% of individuals.
*   **Morphology:** Its size varies from a tiny bony protuberance (simple epiphysis) to a fully formed rib with a head, neck, and tubercle. It extends anterolaterally into the posterior triangle of the neck and may end freely, fuse with the first rib, or reach the manubrium.
*   **Complications (Thoracic Outlet Syndrome):** A long cervical rib runs superior to the brachial plexus and subclavian vessels. It can exert upward traction and compression on the lower trunk of the brachial plexus (C8, T1) and the subclavian artery. 
*   **Symptoms:** Pressure on the neural structures results in paraesthesia (abnormal sensations) along the ulnar border of the forearm and wasting of the intrinsic muscles of the hand. Vascular compression can lead to ischemic changes in the upper limb.

---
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
