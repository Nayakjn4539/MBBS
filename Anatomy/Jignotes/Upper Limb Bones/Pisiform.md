---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 284
---

# Pisiform

### Pisiform Bone

The pisiform is a small, pea-shaped carpal bone located in the proximal row of the wrist. It is uniquely classified as a sesamoid bone because it develops entirely within a muscle tendon.

#### Anatomical Position and Classification
*   **Location:** It is the most medial bone of the proximal row of the carpal bones.
*   **Bone Type:** It is a sesamoid bone that develops within the tendon of the [[flexor carpi ulnaris]] muscle. 

#### Morphological Features and Articulations
*   **Shape:** It is pea-shaped (from the Greek word for pea).
*   **Articular Surface:** The pisiform has only *one* oval articular facet, which is located on the proximal part of its dorsal surface.
*   **Articulation:** It articulates exclusively with the triquetral bone. It does not participate in the [[radiocarpal joint]] (wrist joint) or the midcarpal joint.
*   **Non-Articular Surfaces:** The palmar surface is non-articular. The lateral surface features a distinct groove that accommodates the [[ulnar nerve]].

#### Muscular and Ligamentous Attachments
The pisiform serves as a critical anchor point for several structures in the medial compartment of the hand and wrist.

| Structure Type | Name of Structure | Nature of Attachment |
| :--- | :--- | :--- |
| **Muscle** | flexor carpi ulnaris | Insertion (the bone sits within its tendon) |
| **Muscle** | [[abductor digiti minimi]] | Origin (arises from the pisiform and the tendon of the flexor carpi ulnaris) |
| **Ligament/Fascia** | [[flexor retinaculum]] | Medial attachment point (along with the hook of the [[hamate]]) |

#### Surface Anatomy and Palpation
*   The pisiform is subcutaneous and can be easily palpated at the base of the hypothenar eminence on the medial aspect of the wrist.
*   It becomes highly visible and palpable at the medial end of the distal transverse crease (the junction of the forearm and hand) when the wrist is fully extended.
*   It serves as an important clinical landmark for locating the ulnar nerve and ulnar artery, which pass just lateral to it through the ulnar canal (Guyon's canal).

#### Ossification
*   The pisiform is the last of the carpal bones to ossify.
*   It ossifies from a single secondary center of ossification that typically appears between the **10th to 11th year** of life.

#### Mnemonic for Carpal Bones
To remember the position of the pisiform within the proximal row (lateral to medial):
*   **S**he **L**ooks **T**oo **P**retty, **T**ry **T**o **C**atch **H**er 
    *   **S**caphoid, **L**unate, **T**riquetrum, **P**isiform (Proximal row)
    *   **T**rapezium, **T**rapezoid, **C**apitate, **H**amate (Distal row)

> [!warning] Diagram Alert
> Palmar and dorsal views of the pisiform bone showing the articular facet for the triquetral, the lateral groove for the ulnar nerve, and the muscular attachments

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
