---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1035
---
# Norma Basalis

The exterior of the base of the skull, termed the norma basalis, is anatomically complex and studded with numerous foramina. For the convenience of study, the norma basalis is arbitrarily divided into anterior, middle, and posterior parts. The middle and posterior parts are separated by an imaginary transverse line passing through the anterior margin of the Foramen magnum. 

#### 1. Anterior Part of Norma Basalis
This part is formed by the [[Hard palate]] and the alveolar arches.
*   **Alveolar Arch:** Bears the sockets for the roots of the upper teeth.
*   **Hard Palate:**
    *   *Formation:* The anterior two-thirds are formed by the palatine processes of the maxillae. 
    *   *Foramina and Contents:*
        *   *Incisive fossa:* Transmits the nasopalatine nerve and sphenopalatine vessels.
        *   *Greater palatine foramen:* Transmits the greater palatine nerve and vessels.
        *   *Lesser palatine foramen:* Transmits the lesser palatine nerve and vessels.

#### 2. Middle Part of Norma Basalis
This section extends from the posterior border of the hard palate to the arbitrary transverse line passing through the anterior margin of the foramen magnum.
*   **Median Area:** Displays the posterior border of the vomer.
*   **Key Bony Features:**
    *   *Spine of the sphenoid:* May be sharply pointed or blunt.
    *   *Sulcus tubae:* A groove located between the posteromedial margin of the greater wing of the sphenoid and the petrous temporal bone. It lodges the cartilaginous part of the auditory tube.
*   **Major Foramina and Contents:**
    *   *Foramen ovale:* Transmits the mandibular nerve, lesser petrosal nerve, and accessory meningeal artery.
    *   *Foramen spinosum:* Transmits the middle meningeal vessels and the meningeal branch of the mandibular nerve.
    *   *Foramen lacerum:* Transmits the greater petrosal nerve.
    *   *Carotid canal:* Transmits the internal carotid artery and the carotid autonomic plexus.

#### 3. Posterior Part of Norma Basalis
This region spans from the anterior margin of the foramen magnum backwards.
*   **Median Area:**
    *   *Foramen magnum:* The largest foramen of the skull, oval in shape, and wider behind than in front where it is overlapped on each side by the occipital condyles. It opens upwards into the posterior cranial fossa and downwards into the vertebral canal.
    *   *External occipital crest:* Begins at the posterior margin of the foramen magnum and ends posteriorly and above at the external occipital protuberance.
    *   *External occipital protuberance (Inion):* A prominent projection easily felt in the living at the midline, marking the point where the back of the neck becomes continuous with the scalp.
    *   *Nuchal lines:* The superior and inferior nuchal lines curve laterally and backwards from the protuberance and crest, while the highest nuchal line is occasionally seen above the superior nuchal line.
*   **Lateral Area:**
    *   *Squamous part of the [[Occipital bone]]:* Marked by the superior and inferior nuchal lines.
    *   *Jugular foramen:* A large, elongated opening with its long axis directed forwards and medially, placed at the posterior end of the petro-occipital suture. 
    *   *Styloid process & Stylomastoid foramen:* The stylomastoid foramen is situated posterior to the root of the styloid process, at the anterior end of the mastoid notch.
    *   *Mastoid process:* A large conical projection located posterolateral to the stylomastoid foramen, forming the lateral wall of the mastoid notch.

### Table: Foramina of the Norma Basalis and Their Contents

| Foramen / Canal | Transmitting Structures |
| :--- | :--- |
| **Foramen Ovale** | Mandibular nerve, lesser petrosal nerve, accessory meningeal artery |
| **Foramen Spinosum** | Middle meningeal vessels, meningeal branch of mandibular nerve |
| **Carotid Canal** | Internal carotid artery, carotid autonomic plexus |
| **Petrotympanic Fissure** | Chorda tympani of facial nerve |
| **Stylomastoid Foramen** | Facial nerve |
| **Jugular Foramen (Anterior)** | Inferior petrosal sinus, meningeal branch of the ascending pharyngeal artery |
| **Jugular Foramen (Middle)** | Glossopharyngeal (IX), Vagus (X), and Accessory (XI) nerves |
| **Jugular Foramen (Posterior)** | Internal jugular vein, meningeal branch of the occipital artery |
| **Hypoglossal Canal** | Hypoglossal nerve |
| **Foramen Magnum** | Medulla oblongata, meninges, vertebral arteries, meningeal branches of vertebral arteries, spinal roots of accessory nerves |

> **Mnemonic:** 
> To remember the structures passing through the **Foramen Ovale**, use the word **MALE**:
> *   **M**andibular nerve
> *   **A**ccessory meningeal artery
> *   **L**esser petrosal nerve
> *   **E**missary vein (often present, though the primary contents are the MAL structures)

> [!warning] Diagram Alert
> inferior view of the human skull highlighting the anterior middle and posterior boundaries of the norma basalis along with the major foramina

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
