---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 234
---

# Identification of Fungi from Culture

### Culture Media Used in Mycology

The successful identification of fungi relies heavily on the use of appropriate culture media to isolate and observe the growth of the organism. 

| Culture Media | Purpose / Characteristics |
| :--- | :--- |
| **Sabouraud's dextrose agar (SDA)** | Most commonly used medium in diagnostic mycology. Contains 1% peptone, 4% dextrose, and has a pH of 5.6. |
| **Neutral SDA (Emmons' modification)** | Modified SDA containing 1% neopeptone, 2% dextrose, and a neutral pH of 7.2. |
| **Corn meal agar** & **Rice starch agar** | Nutritionally deficient media used to stimulate the production of a chlamydospore. |
| **Brain heart infusion agar (BHI)** & **Blood agar** | Enriched media required for growing fastidious fungi such as *Cryptococcus* and *[[Histoplasmosis\|Histoplasma]]*. |
| **Niger seed agar** & **Bird seed agar** | Used for the selective growth and identification of *Cryptococcus*. |
| **CHROMagar Candida medium** | Functions as both a selective and differential medium for the speciation of *[[Candida Albicans\|Candida]]*. |

### Culture Conditions

*   **Temperature**: Most fungi grow optimally at 25-30°C. However, dimorphic fungi require simultaneous incubation at both 25°C (to demonstrate the mycelial/mold phase) and 37°C (to demonstrate the yeast phase).
*   **Equipment**: **BOD incubators** (Biological Oxygen Demand incubators) are specially utilized in diagnostic mycology because they are capable of maintaining stable low temperatures.
*   **Incubation Time**: Cultures should generally be incubated for 2-3 weeks to allow slow-growing fungi to develop.
*   **Inhibitory Additives**: Antibiotics such as **cycloheximide** (actidione), **[[chloramphenicol]]**, and **[[gentamicin]]** are often incorporated into the culture media to inhibit unwanted bacterial growth.

### Macroscopic Appearance of the Colony

The preliminary identification of a fungal colony is based on its visible characteristics on the culture plate. 

*Mnemonic to remember Macroscopic Colony Features:* **RPTT** (Rapidly Pigmented Textures & Topography)
*   **R**ate of growth
*   **P**igmentation
*   **T**exture
*   **T**opography

*   **Rate of growth**:
    *   *Rapid growth* (<5 days): Typically seen in saprophytes, yeasts, and agents of opportunistic mycoses.
    *   *Slow growth* (1-4 weeks): Characteristic of agents causing [[subcutaneous mycoses]] and systemic mycoses.
*   **Pigmentation**: Coloration should be observed on both the obverse (surface) and the reverse (underside) of the culture medium.
*   **Texture**: The visual and tactile consistency of the colony. Types include:
    *   Glabrous (waxy or leathery)
    *   Velvety
    *   Yeast-like
    *   Cottony
    *   Granular or powdery
*   **Colony topography**: The surface contours of the colony. Types include:
    *   Rugose (bearing radial grooves)
    *   Folded
    *   Verrucose
    *   Cerebriform (brain-like appearance)

### Microscopic Appearance of Fungi

Microscopic examination is essential to observe the intact structures of the fungus, such as the hyphae and sporulation patterns.

#### 1. Teased Mount
*   A small portion of the fungal colony is teased out from the culture tube using needles.
*   It is mounted on a slide using **Lactophenol cotton blue** (LPCB) stain.
*   *Observation*: Helps identify the nature of the hyphae (e.g., septate vs. aseptate, hyaline vs. phaeoid, narrow vs. wide) and the type of sporulation (e.g., conidia or sporangia).
*   *Disadvantage*: Vigorous teasing can disrupt the intact fungal morphology.

#### 2. Slide Culture Technique
*   Considered a tedious procedure but provides the most accurate *in situ* microscopic appearance of the fungal colony.
*   A sterile slide is placed on a bent glass rod inside a sterile petri dish. Two square agar blocks are placed on the slide, inoculated with the fungus at the margins, and covered with a coverslip. 
*   After incubation at 25°C, LPCB mounts are made from both the coverslip and the underlying slide.

> [!warning] Diagram Alert
> diagram of slide culture technique showing a sterile slide supported on a bent glass rod inside a petri dish with square agar blocks inoculated at the margins and covered with a coverslip

#### 3. Cellophane Tape Mount
*   Clear cellophane tape is gently pressed onto the surface of the fungal colonies on the SDA plate.
*   The tape is then placed onto a drop of LPCB on a glass slide.
*   *Advantage*: Easier to perform than a slide culture while still preserving the *in situ* fungal morphology.

### Other Methods of Identification

Beyond basic morphology, specific tests are utilized for definitive identification of certain fungal groups:

*   **For *Candida* identification**:
    *   **Germ tube test**: Used to identify *[[Candida albicans]]* and *Candida dubliniensis*.
    *   **Dalmau plate culture**
    *   **Sugar fermentation tests**
    *   **Sugar assimilation tests**
*   **For Dermatophytes identification**:
    *   **Hair perforation test**: Distinguishes specific species based on their ability to create wedge-shaped perforations in hair shafts.
    *   **Dermatophyte test medium**
    *   **Dermatophyte identification medium**
    *   **[[Biochemical Tests for bacterial Identification#Urease Test|Urease test]]**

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
