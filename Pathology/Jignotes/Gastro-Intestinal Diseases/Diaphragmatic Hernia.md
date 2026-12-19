---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 565
---

# Diaphragmatic Hernia

### Diaphragmatic Hernia (Hiatus Hernia)

#### Overview and Pathological Concept
A diaphragmatic hernia (most commonly referred to clinically and pathologically as a hiatus hernia) is a structural and anatomical defect where a portion of the stomach protrudes upward through the diaphragmatic esophageal hiatus into the thoracic cavity. 

*   Different morphological patterns of a hiatus hernia exist and are typically identified radiologically or endoscopically. 
*   *Note: While standard medical literature classifies these into sliding and paraesophageal (rolling) types, the provided sources emphasize their mucosal complications and neoplastic risk rather than their pure anatomical sub-classifications.*

> [!warning] Diagram Alert
> structural representation of the diaphragm showing the normal gastro-oesophageal junction versus the morphological patterns of hiatus hernia

#### Clinicopathological Consequences & Complications
The displacement of the gastric mucosa and the mechanical alteration of the gastro-oesophageal junction lead to several chronic pathological states:

1. **Oesophagitis and Mucosal Injury:**
   *   A hiatus hernia disrupts normal anti-reflux mechanisms, leading to chronic reflux of acidic gastric contents.
   *   This results in severe oesophagitis characterized by mucosal erythema, friability, and inflammatory infiltrates.
2. **Barrett's Oesophagus and Ulceration:**
   *   Chronic reflux secondary to a hiatus hernia is frequently associated with the development of [[Barret's Oesophagus|Barrett's oesophagus]].
   *   In this condition, the normal stratified squamous epithelium of the distal esophagus undergoes metaplasia and is replaced by columnar cells (intestinal or gastric type).
   *   Patients frequently develop a [[Peptic Ulcer Disease|peptic ulcer]] specifically located at the altered squamocolumnar junction, classically referred to as a Barrett's ulcer.
3. **Gastrointestinal Bleeding:**
   *   Due to mucosal erosions, ulcers, and chronic inflammation, a hiatus hernia is a well-documented source of [[Upper GI bleeding|gastrointestinal bleeding]].
   *   It is a common differential diagnosis for a positive occult blood test in the stool, alongside other lesions like peptic ulcer, [[gastritis]], and [[esophageal varices]].

#### Role in Gastro-Intestinal Carcinoma
In the context of GI oncology, a hiatus hernia is a critical predisposing factor for oesophageal carcinoma. The sequence of malignant transformation is closely tied to the chronic inflammatory and metaplastic changes it induces:

*   **Malignant Cascade:** Hiatus hernia $\rightarrow$ Chronic Reflux/Oesophagitis $\rightarrow$ Barrett's oesophagus $\rightarrow$ Dysplasia $\rightarrow$ [[Adenocarcinoma]].
*   **Adenocarcinoma Association:** Tumours arising in the lower third of the esophagus have a strong and definite association with Barrett's oesophagus (and by extension, the preceding hiatus hernia).
*   **Other Predisposing Oesophageal Disorders:** Along with hiatus hernia, other structural and inflammatory disorders that predispose to [[Carcinoma of Oesophagus|oesophageal cancer]] include [[Achalasia Cardia|achalasia]], [[oesophageal diverticula]], and Plummer-Vinson syndrome.

#### Summary of Pathological Associations

| Pathological Finding | Mechanism / Link to Hiatus Hernia | Clinical Consequence |
| :--- | :--- | :--- |
| **Oesophagitis** | Acid reflux due to altered sphincter competence. | Heartburn, mucosal friability. |
| **Barrett's oesophagus** | Metaplasia of squamous epithelium to columnar cells. | Pre-malignant lesion. |
| **Barrett's ulcer** | Peptic ulcer forming at the new squamocolumnar junction. | Pain, potential for bleeding. |
| **Occult blood** | Micro-haemorrhage from inflamed or ulcerated mucosa. | Positive stool test, chronic anaemia. |
| **Oesophageal carcinoma** | Dysplastic transformation of metaplastic mucosa (especially adenocarcinoma). | Dysphagia, weight loss, high mortality. |

#### Memory Aid: Complications of Hiatus Hernia
To easily remember the pathological associations and downstream complications of a Hiatus Hernia, use the mnemonic **HABIT**:
*   **H**aemorrhage $\rightarrow$ Presents as a positive occult blood test.
*   **A**denocarcinoma $\rightarrow$ Greatly increased risk of oesophageal carcinoma.
*   **B**arrett's $\rightarrow$ Promotes the development of Barrett's oesophagus and the associated Barrett's ulcer.
*   **I**nflammation $\rightarrow$ Chronic oesophagitis.
*   **T**hickening/Strictures $\rightarrow$ Fibrosis and structural changes from chronic reflux injury.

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
