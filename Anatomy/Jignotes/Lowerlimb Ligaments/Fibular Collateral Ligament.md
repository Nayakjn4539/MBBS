---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 816
---

# Fibular Collateral Ligament

### Fibular Collateral Ligament (Lateral Collateral Ligament)

The fibular collateral ligament is a prominent, strong, and cord-like extracapsular ligament positioned on the lateral aspect of the [[knee joint]].

#### Morphological Significance

- Morphologically, it represents the degenerated femoral attachment of the **peroneus longus** muscle.

#### Dimensions and Appearance

- **Shape:** Strong, rounded, and cord-like (in contrast to the broad, flat medial collateral ligament).
- **Length:** Approximately 5 cm long.

#### Attachments

- **Superior Attachment:** Attached to the lateral epicondyle of the femur, located just above the popliteal groove.
- **Inferior Attachment:** Attached to the head of the fibula, positioned just in front of its apex.

#### Important Relations

- **Superficial/Inferior Relation:** As it reaches its inferior attachment, it is embraced by the tendon of the [[biceps femoris]] muscle, which splits into laminae around the ligament to insert onto the fibular head.
- **Deep Relation:** It is separated from the lateral meniscus by the intervening tendon of the [[popliteus]] muscle.
- **Joint Capsule:** It is entirely **free from the joint capsule**.
- **Neurovascular Relations:** The inferior lateral genicular vessels and nerve pass deep to the ligament, physically separating it from the fibrous capsule of the knee joint.

> [!warning] Diagram Alert
> lateral aspect of the knee joint demonstrating the cord like fibular collateral ligament separated from the lateral meniscus by the popliteus tendon and embraced inferiorly by the biceps femoris tendon

#### Summary of the Fibular Collateral Ligament

| Feature                      | Anatomical Description                                    |
| :--------------------------- | :-------------------------------------------------------- |
| **Ligament Type**            | Extrinsic (extracapsular) ligament of the knee            |
| **Superior Attachment**      | Lateral epicondyle of the femur                           |
| **Inferior Attachment**      | Head of the fibula (anterior to the apex)                 |
| **Morphological Remnant**    | Degenerated tendon of the peroneus longus                 |
| **Relationship to Meniscus** | Separated from the lateral meniscus (by popliteus tendon) |

#### Clinical Anatomy

- **Mechanism of Injury:** The fibular collateral ligament is primarily injured during extreme **varus stress** (a medially directed force applied to the medial aspect of the knee, pushing the joint outward) or severe hyperextension.
- **Lack of Meniscal Involvement:** Because the ligament is separated from the lateral meniscus by the popliteus tendon and is not attached to the joint capsule, tears of the fibular collateral ligament are rarely accompanied by lateral meniscus tears. This is a direct contrast to the medial side of the knee, where the collateral ligament and meniscus are commonly injured together.

#### Mnemonic

To remember the key characteristics of this ligament, use **FCL**:

- **F**irm, **C**ord-like **L**igament.
- **F**ree from the **C**apsule and **L**ateral meniscus!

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
