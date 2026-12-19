---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 519
---

# Upper Respiratory Tract

### Overview of the Upper Respiratory Tract

The upper respiratory tract consists of all structures from the nose to the vocal cords. Its primary physiological roles are to conduct air, condition inspired air (warming and humidifying), filter and clear particulates, provide host defense, enable olfaction, and prevent aspiration of food and fluids into the lower airways. 

> [!warning] Diagram Alert
> anatomical illustration of the upper respiratory tract showing the nose, paranasal sinuses, pharynx divisions, and larynx

---

### Components of the Upper Respiratory Tract

#### 1. Nose and Nasal Cavity
The nose serves as the primary point of entry for inhaled air and plays a critical role in filtering, warming, and humidifying it before it reaches the [[trachea]].
*   **Anatomy & Surface Area:** The volume of the adult nasal cavity is approximately 20 mL, but its surface area is vastly expanded by the nasal turbinates (superior, middle, and inferior).
*   **Epithelial Lining:** Lined by respiratory epithelial cells interspersed with surface secretory cells. 
*   **Host Defense:** The surface secretory cells produce [[immunoglobulins]], [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]], and [[interferons]], acting as the first line of immunological defense. The nose effectively filters and entraps particles larger than 10 Âµm in size.
*   **Olfaction:** The nose enables the sense of smell via neuronal endings located in the roof of the nose above the superior turbinate. These transmit impulses through the cribriform plate to the [[olfactory bulb]].

#### 2. Paranasal Sinuses
The [[paranasal sinuses]] are air-filled cavities surrounding the nasal passages. They include the **frontal sinus**, **maxillary sinus**, **sphenoid sinus**, and **ethmoid sinus**. 
*   **Epithelium:** They are lined by ciliated epithelial cells that facilitate mucus movement, clearing the main nasal passages approximately every 15 minutes.
*   **Functions:**
    1.  Lighten the weight of the skull, making an upright posture easier to maintain.
    2.  Provide resonance to the voice.
    3.  Protect the brain from frontal facial trauma.
*   **Clinical Correlation - Sinusitis:** The sinuses empty into the nasal turbinates through openings called ostia. During nasal edema or inflammation, these ostia are easily obstructed, leading to retention of secretions and secondary bacterial infection (sinusitis). The maxillary sinus is highly susceptible to this because its ostium is located at its upper edge, making gravity-assisted drainage difficult.

#### 3. Pharynx
The [[pharynx]] is a muscular tube divided into three distinct anatomical sections:
*   **[[Nasopharynx]]:** The most anterior portion (2-3 cm wide, 3-4 cm long) located behind the nose. 
    *   Connects the nose and mouth via an isthmus (canals), enabling both oral and nasal breathing.
    *   Houses the [[adenoids]] (also known as pharyngeal tonsils), which are masses of lymphoid tissue that fight infections.
    *   Connects to the middle ear cavity via the eustachian tubes, which equalize middle ear pressure with atmospheric pressure and drain lymphatic fluid.
*   **[[Oropharynx]]:** Separated from the nasopharynx by the soft palate and ends inferiorly at the [[epiglottis]].
*   **[[Laryngopharynx]]:** Begins at the epiglottis and ends at the esophagus. Its primary role is to regulate the passage of food into the esophagus and air into the [[Anantomical development of lungs|lungs]]. Edema in these structures due to infections can significantly increase airway resistance.

#### 4. Larynx and Glottis
The [[larynx]] serves as the gateway to the lower respiratory tract and consists of the epiglottis, arytenoid cartilage, and vocal cords.
*   **Aspiration Protection:** During the act of swallowing (which takes ~2 seconds), coordinated muscle reflexes cause the epiglottis and arytenoid cartilage to act as a protective hood over the vocal cords. This tightly closes the airway, preventing the aspiration of food and liquids into the lower respiratory tract while directing them into the esophagus.
*   **Clinical Correlation:** Patients with certain neuromuscular diseases may lose these coordinated swallowing reflexes, making them highly susceptible to aspiration of food/fluids and secondary [[aspiration pneumonia]].

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
