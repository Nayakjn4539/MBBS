---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 279
---

# Giardia Lamblia

### Classification and History
* **Organism:** Giardia lamblia (also referred to as Giardia intestinalis or Giardia duodenalis)
* **Taxonomy:** Protozoa > Flagellates > Intestinal flagellates
* **Discovery:** First observed by A.V. Leeuwenhoek in 1681 in his own stool. 

### Morphology
The parasite exists in two distinct morphological stages:

#### 1. Trophozoite (Vegetative Stage)
* **Size:** 10–20 µm in length and 5–15 µm in width.
* **Shape:** Pear-shaped, tear-drop, or tennis racket-shaped in front view; spoon-shaped in lateral view. 
* **Motility:** Exhibits a characteristic falling leaf-like motility.
* **Structural Features:** 
  * Bilaterally symmetrical, commonly described as looking like an "old man with glasses" or a "monkey face."
  * Possesses two centrally placed nuclei.
  * Ventral surface contains two adhesive disks (sucking disks) for attachment to the intestinal mucosa.
  * Has four pairs of [[flagella]] (total of 8) originating from blepharoplasts.
  * Contains two median bodies and a central axostyle.
* **Replication:** Multiplies actively by longitudinal binary fission.

> [!warning] Diagram Alert
> structure of Giardia lamblia trophozoite showing two nuclei, adhesive disks, and four pairs of flagella

#### 2. Cyst (Infective and Diagnostic Stage)
* **Size:** Oval-shaped, measuring 11–14 µm in length and 7–10 µm in width.
* **Nuclei:** A mature, infective cyst contains four nuclei; immature cysts contain two.
* **Internal Structures:** Cytoplasm contains remnants of axonemes and median bodies.
* **Resistance:** Highly resistant to gastric acidity, desiccation, and standard chlorination of water systems.

> [!warning] Diagram Alert
> oval cyst of Giardia lamblia with four nuclei and central axoneme remnants

### Life Cycle
* **Host:** Completes its life cycle in a single definitive host (Man). No intermediate host is required.
* **Infective Form:** Mature quadrinucleate cyst.
* **Mode of Transmission:** 
  * Fecal-oral route via ingestion of contaminated food or water.
  * Commonly associated with unfiltered stream or lake water, causing Traveler's diarrhea.
* **Pathways in the Host:**
  * **Excystation:** Occurs in the stomach and duodenum. One cyst produces two trophozoites.
  * **Multiplication:** Trophozoites reside in the [[Parts of GI System|duodenum]] and upper jejunum. They firmly attach to the brush border epithelium using their adhesive disks but do not invade the tissue.
  * **Encystation:** As trophozoites travel down to the colon, unfavorable conditions trigger encystation.
* **Excretion:** Both cysts and trophozoites are passed in feces. Trophozoites rapidly disintegrate in the environment, while cysts survive to infect the next host.

### Pathogenesis and Clinical Features
* **Disease:** [[Giardiasis]] (the most commonly diagnosed parasitic intestinal disease in the USA).
* **Pathogenesis:** Direct mechanical irritation and mucosal blunting of the intestinal villi by the adhesive disks of massive numbers of trophozoites. There is no tissue invasion and no blood in the stool. 
* **Clinical Presentation:**
  * **Asymptomatic carriage:** The most common outcome.
  * **Acute Giardiasis:** Incubation period of 1-3 weeks. Sudden onset of watery, foul-smelling diarrhea, flatulence, and abdominal cramps.
  * **Chronic Giardiasis:** Leads to massive [[malabsorption syndrome]]. The mechanical blockage of the mucosa prevents fat absorption, resulting in [[Bile Salts|Steatorrhea]] (passage of frothy, pale, offensive, and fat-rich stools) and significant weight loss.

*Mnemonic for Giardiasis presentation:* **FADS**
* **F** - Foul-smelling, frothy stool
* **A** - Abdominal cramps
* **D** - Diarrhea (Traveler's)
* **S** - Steatorrhea / Sucking disks (attachment mechanism)

### Laboratory Diagnosis

**1. Stool Examination (Microscopy)**
* **Direct Wet Mount:**
  * *Saline mount:* Demonstrates the falling leaf-like motility of live trophozoites (typically seen in acute diarrheal stools).
  * *Iodine mount:* Highlights the internal nuclear details of the cysts (typically seen in formed stools).
* **Concentration Techniques:** Formol-ether sedimentation is used when the parasitic load is low to concentrate cysts.
* **Permanent Stains:** Trichrome stain or Iron-hematoxylin stain provides accurate structural morphology and permanent records.

**2. Antigen Detection (Copro-antigen)**
* Detects Giardia specific antigen in the stool using [[Enzyme-Linked Immunosorbent Assay|ELISA]] or Direct fluorescent antibody test (DFA).
* Highly sensitive (>90%) and specific. Extremely useful when microscopy is negative or during outbreak situations. Included in the Triage parasite panel.

**3. Duodenal Sampling**
* **Entero-Test (String test):** A weighted gelatin capsule attached to a string is swallowed. The string absorbs duodenal fluid and is retrieved after a few hours to be examined microscopically for trophozoites.
* Duodenal aspirate or endoscopic biopsy can also be used if stool exams are repeatedly negative.

**4. Molecular Methods**
* [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) targets specific parasite DNA in stool or water samples.

### Treatment and Prevention

| Drug Category | Agent | Comments |
| :--- | :--- | :--- |
| **First-Line Therapy** | [[Metronidazole]], [[Tinidazole]], or [[Ornidazole]] | Nitroimidazole compounds that are highly effective against both cysts and trophozoites. |
| **Alternative Therapy** | [[Nitazoxanide]], Quinacrine, [[Paromomycin]] | Used if standard therapies fail. Paromomycin is a luminal agent sometimes used in pregnancy. |

* **Prevention:** Improved personal hygiene, thorough handwashing, boiling of drinking water, and strict water filtration (as the cysts can survive standard water chlorination protocols).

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
