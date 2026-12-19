---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 207
---

# Trichotillomania

Trichotillomania (also referred to as trichotillosis or neuromechanical alopecia) is a neurosis and an obsessive-compulsive disorder characterized by a recurrent, abnormal urge to pull out one's own hair. 

#### Epidemiology
* **Age:** It is 7 times more common in children than in adults.
* **Sex:** Females (girls) are affected 2.5 times more frequently than males (boys).

#### Clinical Features
* **Sites of Involvement:** The most frequently involved sites are the frontal region of the scalp, eyebrows, eyelashes, and the beard. Less commonly, adults may pull out their pubic hair.
* **Scalp Morphology:** Typically presents as irregular, bizarrely shaped, or linear bald patches. A classic presentation on the scalp is the "Friar Tuck" pattern, which involves vertex alopecia and crown alopecia.
* **Hair Characteristics:** There is an incomplete loss of hair within the affected patches. The remaining hairs are broken and display noticeable differences in length.
* **Associated Cutaneous Signs:** Perifollicular hemorrhage is frequently noted.
* **Nail Findings:** Examination of the nails may reveal evidence of onychophagy (nail biting), but importantly, nail pits are absent.

> [!warning] Diagram Alert
> drawing of a scalp with bizarrely shaped patches of incomplete hair loss showing broken hairs of varying lengths and perifollicular hemorrhage

> **Mnemonic for Trichotillomania:**
> Remember the word **PULL**:
> **P**atches are bizarrely shaped with incomplete hair loss.
> **U**neven hair lengths due to constant breakage.
> **L**ocalized to reachable areas like the frontal scalp, eyebrows, and eyelashes.
> **L**eads to trichobezoar or Rapunzel syndrome.

#### Complications
* **Trichophagia:** The compulsive ingestion of the pulled hair.
* **Trichobezoar:** Accumulation of hair forms a solid mass in the stomach, which can lead to intermittent gastric outlet obstruction.
* **Rapunzel syndrome:** A rare and severe diagnosis made when the tail of the trichobezoar extends from the main mass in the stomach down into the small intestine or large intestine.

#### Clinical Diagnosis & Evaluation
* **History Taking Strategy:** When evaluating characteristic areas of [[Alopecia Areata|alopecia]], clinicians should ask "how" the patient removes the hair rather than "if" they pull it.
* **The Skin Window Test:** Shaving a 3-cm² area in the involved scalp leaves the hairs too short to be successfully plucked. The observation of normal hair regrowth in this isolated "skin window" within 3 weeks confirms the diagnosis.

#### Histopathology
* **Optimal Biopsy Method:** A scalp biopsy processed with transverse (horizontal) sectioning provides the best diagnostic yield.
* **Microscopic Findings:** Key features include empty anagen follicles, the presence of catagen hairs, pigment casts within the infundibulum, trichomalacia, and hemorrhage.

#### Differential Diagnosis: Trichotillomania vs. Alopecia Areata
Trichotillomania must be distinguished from alopecia areata, as they can share overlapping features but have distinct pathophysiological mechanisms.

| Feature | Trichotillomania | Alopecia Areata |
| :--- | :--- | :--- |
| **Hair Shaft** | Broken hairs of varying lengths | "Exclamation point" hairs (tapered proximal ends) |
| **Pattern of Loss** | Incomplete loss; bizarre, irregular patches | Complete loss; well-demarcated, round/oval patches |
| **Nail Changes** | Onychophagy without pitting | Fine, regular, geometric pitting |
| **Cutaneous Signs** | Perifollicular hemorrhage may be seen | No scarring, no scaling, and no inflammation |
| **Histopathology** | Empty anagen follicles, trichomalacia, pigment casts | Peribulbar lymphocytes ("swarm of bees" appearance) and inflammatory cells within fibrous tract remnants |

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
