---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 286
---

# Clinical Uses of Androgens and Anabolic Steroids

### Clinical Uses of [[Androgens]]

Androgenic steroids like [[testosterone]] and its esters are primarily used for hormone replacement therapy and specific endocrine disorders.

*   **Male Hypogonadism:** Used as hormone replacement in males with primary hypogonadism (due to testicular dysfunction) or secondary hypogonadism (due to failure of the Adrenal Gland or [[pituitary gland]]). Preparations include testosterone esters (e.g., testosterone enanthate, testosterone cypionate) given via intramuscular injection, and transdermal testosterone preparations.
*   **[[Osteoporosis]]:** Indicated for the treatment of osteoporosis specifically in elderly males.
*   **Chronic Wasting / [[HIV  AIDS|HIV]]:** Administered to HIV patients with low testosterone levels to successfully increase muscle mass and muscle strength.
*   **Menopausal Symptoms:** Formulations of testosterone or its derivatives (e.g., methyltestosterone) may be prescribed in combination with [[estrogen]] for women experiencing menopausal symptoms that are unresponsive to estrogen therapy alone.
*   **[[Endometriosis]] and Fibrocystic Breast Disease:** Treated using [[Danazol]], which is a weak androgen that also possesses notable antiestrogenic activity.

### Clinical Uses of [[Anabolic Steroids]]

Anabolic steroids are synthetic androgens designed to have a higher ratio of anabolic (protein-building) activity compared to androgenic (virilizing) activity. Common examples include nandrolone decanoate, oxandrolone, and stanozolol.

*   **Catabolic States and Recovery:** Administered during recovery from acute illness, severe trauma, major surgery, or [[burns]] to reduce nitrogen loss and to improve appetite and the overall feeling of well-being.
*   **Refractory Anaemias:** Historically used for aplastic anaemia, hypoplastic anaemia, and haemolytic anaemia because they effectively stimulate [[erythropoiesis]] and increase [[Red Cell Count#Red Blood Cell Count|red blood cell count]]. Currently, [[erythropoietin]] therapy is considered much more effective for these conditions.
*   **Osteoporosis:** Sometimes utilized for senile osteoporosis or bone loss due to prolonged immobilization, although [[bisphosphonates]] are now the preferred first-line agents.
*   **Suboptimal Growth in Boys:** Can induce brief spurts in linear growth in boys, though their use is highly controversial and somatropin is much preferred. Prolonged use for more than 6 months is not recommended, as it can cause premature closure of the epiphyses and permanently stunt ultimate stature.

**Mnemonic to remember the uses of Anabolic Steroids:** **NOSE**
*   **N**egative nitrogen balance (Catabolic states, severe illness, burns).
*   **O**steoporosis (Senile or immobilization-induced).
*   **S**uboptimal growth in boys.
*   **E**rythropoiesis stimulation (Refractory anaemias like aplastic anaemia).

### Illicit and Unapproved Uses

*   **Athletics and Bodybuilding:** Anabolic steroids are widely misused by athletes to unnaturally increase lean body mass, muscle strength, and athletic endurance. This practice is strictly illegal in sports, and athletes are routinely screened for these substances via the dope test.
*   **Anti-aging and Performance Enhancement:** [[Dehydroepiandrosterone]] (DHEA), a natural precursor to testosterone and estrogen, is frequently touted as an anti-aging hormone and performance enhancer. There is no definitive medical evidence supporting these claims at normal therapeutic doses.

### Summary of Drug Indications

| Drug Category | Common Examples | Primary Clinical Indications |
| --- | --- | --- |
| **Classical Androgens** | Testosterone enanthate, Testosterone cypionate, Methyltestosterone | Male hypogonadism, Osteoporosis (in males), Menopausal symptoms (adjunct with estrogen). |
| **Weak Androgens** | Danazol | Endometriosis, Fibrocystic breast disease. |
| **Anabolic Steroids** | Nandrolone, Oxandrolone, Stanozolol | Catabolic states, Aplastic anaemia, Suboptimal growth. |

> [!warning] Diagram Alert
> Flowchart detailing the clinical indications for androgenic steroids versus anabolic steroids, highlighting the divergence in therapeutic pathways from the common precursor testosterone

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
