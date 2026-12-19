---
status: pending
tags: []
subject: Pediatrics
topic: Otorhinolaryngology
up: 310
---

# Micrognathia

**Definition**
Micrognathia refers to a disproportionately small [[mandible]] (lower jaw). Clinically, it presents as a severely receding chin. While it can occur as an isolated congenital defect, it is frequently associated with various genetic and developmental syndromes.

**Etiology and Associated Syndromes**
*   **Pierre Robin sequence**: A classic triad of micrognathia, cleft palate, and glossoptosis (posterior displacement of the tongue). The abnormally small jaw forces the developing tongue upward, preventing the closure of the secondary palate and leading to airway issues.
*   **Hemifacial microsomia**: Often presents as asymmetric or unilateral mandibular hypoplasia along with ear and facial nerve defects.
*   **[[DiGeorge syndrome]]** (22q11.2 deletion): Characterized by micrognathia, hypertelorism, low-set ears, short philtrum, and thymic hypoplasia.
*   **Treacher Collins syndrome** (Mandibulofacial dysostosis): An autosomal dominant condition resulting in bilateral mandibular hypoplasia, malar hypoplasia, and downward-slanting eyes.
*   **Trisomy 18** (Edwards syndrome): Features include micrognathia, prominent occiput, overlapping fingers, rocker-bottom feet, and [[congenital heart disease]]. 

**Clinical Features and Complications**
*   **Airway obstruction**: The most critical and immediate complication in neonates. A small mandible forces the tongue to be displaced posteriorly (glossoptosis), which physically obstructs the upper airway and can cause severe [[Respiratory distress syndrome|respiratory distress]] and [[stridor]].
*   **Feeding difficulties**: Infants struggle with suck-swallow coordination, leading to poor intake, choking, and a high risk of [[aspiration pneumonia]].
*   **Dental overcrowding**: Due to the restricted space in the underdeveloped mandibular arch, emerging teeth lack adequate room, leading to severe malocclusion.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Pierre Robin sequence starting from mandibular hypoplasia leading to glossoptosis, failed palatal fusion, and subsequent airway obstruction

**Management and Treatment**
The management of micrognathia is largely dictated by the severity of the airway and feeding compromise.
*   **Conservative Management**: Milder cases often resolve spontaneously as the child grows and the mandible catches up in size. 
*   **Positional Therapy**: For neonates experiencing breathing difficulties, prone nursing (placing the baby on their stomach) utilizes gravity to pull the tongue forward and relieve the airway obstruction.
*   **Airway Interventions**: 
    *   Insertion of an oropharyngeal airway or a nasopharyngeal tube may be required for infants who do not respond to positional changes.
    *   Severe, life-threatening airway compromise may necessitate early [[tracheostomy]] to bypass the upper airway obstruction.
*   **Feeding Support**: Specialized cleft feeding nipples or nasogastric tube feeding may be temporarily needed to ensure adequate caloric intake and prevent [[failure to thrive]].
*   **Surgical Correction**: In severe cases, especially those associated with syndromes like Treacher Collins syndrome or severe Pierre Robin sequence, distraction osteogenesis of the mandible is performed to physically lengthen the jawbone and permanently expand the posterior airway. 

> **Mnemonic for Syndromes associated with Micrognathia:**
> **"TED's Jaw is Petite"**
> **T** = Treacher Collins syndrome
> **E** = Edwards syndrome (Trisomy 18)
> **D** = DiGeorge syndrome
> **P** = Pierre Robin sequence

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
