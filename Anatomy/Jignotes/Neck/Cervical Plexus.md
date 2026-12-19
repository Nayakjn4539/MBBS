---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1122
---
# Cervical Plexus

The cervical plexus is a network of nerve fibers that supplies the skin and musculature of the neck, as well as portions of the head and shoulders. It is essential for sensory innervation of the neck and motor innervation to the infrahyoid "strap" muscles and the diaphragm.

### Formation and Location
*   **Formation:** It is formed by the Ventral rami of the upper four cervical spinal nerves (**C1, C2, C3, and C4**).
*   **Location:** The plexus is situated deep in the neck, lying anterior to the levator scapulae and middle scalene muscles, and deep to the internal jugular vein and the [[Sternocleidomastoid]] muscle. 

> [!warning] Diagram Alert
> Formation and branches of the cervical plexus including the ansa cervicalis and phrenic nerve

---

### Branches of the Cervical Plexus
The branches of the cervical plexus are broadly classified into two main categories: **Cutaneous (Sensory) branches** and **Motor (Muscular) branches**.

#### 1. Cutaneous (Sensory) Branches
The cutaneous branches emerge from behind the middle of the posterior border of the sternocleidomastoid muscle, a site clinically referred to as the *nerve point of the neck*. They spread out to supply the skin of the neck, upper thorax, scalp, and ear.

| Nerve | Root Value | Area of Sensory Distribution |
| :--- | :--- | :--- |
| **Lesser occipital nerve** | C2 | Skin of the upper neck and scalp behind the auricle (ear). |
| **Great auricular nerve** | C2, C3 | Skin over the parotid gland, the angle of the mandible, and the lower posterior surface of the auricle. |
| **Transverse cervical nerve** | C2, C3 | Skin over the anterior triangle of the neck. |
| **Supraclavicular nerves** | C3, C4 | Skin over the shoulder, upper pectoral region, and clavicle (descends as medial, intermediate, and lateral branches). |

> **Mnemonic for Cutaneous Branches:**
> **L**et's **G**o **T**o **S**leep!
> * **L**esser occipital
> * **G**reat auricular
> * **T**ransverse cervical
> * **S**upraclavicular

*(Note: Another popular mnemonic for the nerves appearing in the posterior triangle is **GLAST**: **G**reat auricular, **L**esser occipital, **A**ccessory nerve, **S**upraclavicular, **T**ransverse cervical).*

#### 2. Motor (Muscular) Branches
The motor branches supply the deep muscles of the neck, the infrahyoid muscles, and the diaphragm.

**A. [[Ansa cervicalis]] (C1–C3)**
This is a loop of nerves lying superficial to the carotid sheath in the anterior triangle of the neck. It provides motor innervation to most of the infrahyoid muscles.
1.  **Superior Root (*Descendens Hypoglossi*):** Formed by **C1** fibers that initially hitchhike along the [[Hypoglossal nerve]] (CN XII) before descending in the neck.
2.  **Inferior Root (*Descendens Cervicalis*):** Formed by the union of fibers from **C2 and C3**.
3.  **Union:** The superior and inferior roots unite to form a loop that supplies the *sternohyoid*, *sternothyroid*, and *inferior belly of the omohyoid*. The *superior belly of the omohyoid* is supplied directly by the superior root.

**B. Direct Branches Hitchhiking with CN XII**
*   **Nerve to Thyrohyoid:** Contains C1 fibers.
*   **Nerve to Geniohyoid:** Contains C1 fibers.

**C. [[Phrenic nerve]] (C3, C4, C5)**
*   **Root Value:** Primarily **C4**, with minor contributions from C3 and C5. 
*   **Function:** It is a vital mixed nerve. It provides *sole motor supply* to its corresponding half of the diaphragm. It also provides *sensory supply* to the central tendon of the diaphragm, mediastinal pleura, and fibrous pericardium.
*   **Clinical Pearl:** Irritation of the diaphragm or surrounding serous membranes (like the gallbladder or pericardium) can present as referred pain to the tip of the shoulder (C3, C4 dermatomes) via the phrenic nerve.

**D. Other Deep Motor Branches**
*   **Segmental branches** supply the prevertebral muscles, including the *longus capitis*, *longus colli*, and *scalenus anterior and medius*.
*   **Proprioceptive fibers** pass to the sternocleidomastoid (C2, C3) and trapezius (C3, C4) to assist the spinal accessory nerve (CN XI).

---

### Summary Table of Motor Supply

| Nerve Branch | Root Value | Muscle(s) Supplied |
| :--- | :--- | :--- |
| **Superior Root of Ansa Cervicalis** | C1 | Superior belly of omohyoid |
| **Ansa Cervicalis (Loop)** | C1, C2, C3 | Sternohyoid, Sternothyroid, Inferior belly of omohyoid |
| **Nerve to Thyrohyoid** | C1 | Thyrohyoid |
| **Nerve to Geniohyoid** | C1 | Geniohyoid |
| **Phrenic Nerve** | C3, C4, C5 | Diaphragm |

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
