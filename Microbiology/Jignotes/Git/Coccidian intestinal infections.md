---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 519
---

# Coccidian intestinal infections

### Classification and Overview of Intestinal Coccidia

Coccidian parasites belong to the phylum Sporozoa (also known as Apicomplexa). The medically important species that primarily infect the human gastrointestinal tract include *Cryptosporidium parvum*, *Cyclospora cayetanensis*, and *Isospora belli* (also referred to as *Cystoisospora belli*). *Sarcocystis* species can also cause intestinal sarcocystosis.

These organisms share several core characteristics:
*   They are obligate intracellular parasites that invade the [[Simple diffusion|epithelial cells]] of the intestinal villi.
*   They are significant causes of [[AIDS#Opportunistic Infections|opportunistic infections]] in humans, particularly causing severe, life-threatening diarrheal diseases in immunocompromised individuals such as patients with [[AIDS]].
*   The diagnostic and infective form excreted in feces is the oocyst.
*   They are classified as acid-fast protozoa and are best visualized using a modified acid-fast stain.

---

### Specific Coccidian Pathogens

#### 1. *Cryptosporidium parvum*
*   **Pathogenesis:** The parasite infects the brush border epithelium of the small intestine. It is a leading cause of severe gastroenteritis and watery diarrhea.
*   **Morphology:** The oocyst is small, round, and measures 4–6 µm in diameter. Each mature oocyst contains four sporozoites.
*   **Diagnosis:** Diagnosed by detecting acid-fast oocysts in stool via modified acid-fast stain. Antigen detection can also be performed rapidly using the Triage parasite panel. 
*   **Treatment:** [[Nitazoxanide]] is utilized for treatment, while [[Paromomycin]] (an aminoglycoside that inhibits protein synthesis) can be given, though it is often not highly effective.

#### 2. *Cyclospora cayetanensis*
*   **Disease:** Causes cyclosporiasis, presenting with prolonged [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Morphology:** The oocyst is medium-sized and round, measuring 8–10 µm. It contains two sporocysts, each of which houses two sporozoites.
*   **Diagnosis:** Visualization of the oocyst in stool samples using a modified acid-fast stain.
*   **Treatment:** Nitazoxanide is an effective therapeutic agent.

#### 3. *Isospora belli* (*Cystoisospora belli*)
*   **Pathogenesis:** Causes isosporiasis. The organism invades the small bowel, leading to histopathological changes such as villous atrophy, crypt hyperplasia, and the infiltration of [[Neutrophil Structure and Function|eosinophils]] into the lamina propria. Both asexual and sexual stages of the parasite replicate within the parasitophorous vacuoles of the host's [[Absorption of Carbohydrates|enterocytes]].
*   **Morphology:** The oocyst is notably large and oval-shaped, measuring 20–30 µm. It contains two sporocysts, with each containing four sporozoites.
*   **Diagnosis:** Diagnosed primarily by stool microscopy using a modified acid-fast stain. When the oocyst load is low, stool concentration using Sheather's sugar flotation technique is recommended. Examination of duodenal aspirates can also yield a positive diagnosis if stool exams are negative.
*   **Treatment:** Nitazoxanide is indicated for infection.

---

### Comparative Morphology of Intestinal Coccidia

| Parasite | Oocyst Shape | Oocyst Size | Internal Structure |
| :--- | :--- | :--- | :--- |
| *Cryptosporidium parvum* | Round | 4–6 µm | 4 sporozoites (no sporocysts) |
| *Cyclospora cayetanensis* | Round | 8–10 µm | 2 sporocysts with 2 sporozoites each |
| *Isospora belli* | Oval | 20–30 µm | 2 sporocysts with 4 sporozoites each |

*Mnemonic to remember the relative sizes of the oocysts:*
**C**ryptosporidium is **C**ute (Smallest: 4-6 µm)
**C**yclospora is **C**hunky (Medium: 8-10 µm)
**I**sospora is **I**mmense (Largest: 20-30 µm)

> [!warning] Diagram Alert
> Comparison of oocyst morphology of Cryptosporidium, Cyclospora, and Isospora highlighting size differences and internal sporozoite arrangements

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
