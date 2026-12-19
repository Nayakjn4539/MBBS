---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1012
---

# Emery-Dreifuss Muscular Dystrophy

The provided sources do not contain any information about Emery-Dreifuss Muscular Dystrophy. The following information is drawn from my general medical knowledge to answer your query. You may want to independently verify this information, as it comes from outside the given sources.

### Emery-Dreifuss Muscular Dystrophy (EDMD)

Emery-Dreifuss Muscular Dystrophy (EDMD) is a rare, inherited form of muscular dystrophy that primarily affects the skeletal muscles and the heart. It is characterized by a specific clinical triad and is part of a group of conditions known as nuclear envelopathies (disorders caused by defects in the nuclear envelope of cells).

#### Clinical Triad
The disease usually presents in early childhood or adolescence and is defined by three hallmark features:
1. **Early Joint Contractures:** Unlike most other muscular dystrophies where muscle weakness precedes joint issues, contractures in EDMD occur early. They most commonly affect the Achilles tendons (causing toe-walking), the elbows (preventing full extension), and the posterior cervical muscles (limiting neck flexion and causing a rigid spine).
2. **Slowly Progressive Muscle Weakness:** Muscle wasting and weakness initially follow a humeroperoneal distribution. This means it predominantly affects the muscles of the upper arms (biceps and triceps) and the lower legs (peroneal muscles). As the disease advances over decades, weakness can spread to involve the pelvic and shoulder girdle muscles.
3. **Cardiac Involvement:** Cardiac complications are the most critical aspect of EDMD and typically manifest in early adulthood. Patients develop severe conduction defects (such as atrioventricular block), atrial arrhythmias, and dilated cardiomyopathy. These cardiac issues carry a high risk of sudden cardiac death or stroke (due to emboli from atrial fibrillation) if left untreated.

#### Genetics and Pathogenesis
EDMD is caused by mutations in genes that encode proteins integral to the nuclear envelope, disrupting the structural integrity of the nucleus and altering normal gene expression in muscle and cardiac cells. 
* **X-Linked Recessive (Classic EDMD):** This is the most common form, primarily affecting males. It is caused by a mutation in the *EMD* gene, which encodes the protein **emerin**.
* **Autosomal Dominant (and rarely Autosomal Recessive):** These forms are primarily caused by mutations in the *LMNA* gene, which encodes **lamin A and lamin C**. Mutations in this gene can also cause a variety of other overlapping syndromes collectively termed "laminopathies."
* Other rarer mutations (e.g., *FHL1*, *SYNE1*, *SYNE2*) have also been associated with EDMD-like phenotypes.

#### Diagnostic Evaluation
* **Laboratory Studies:** Serum creatine kinase (CK) levels are typically mildly to moderately elevated (unlike the massive elevations seen in Duchenne muscular dystrophy).
* **Electromyography (EMG):** Generally reveals myopathic changes, though neuropathic features may occasionally be observed.
* **Cardiac Workup:** Routine electrocardiograms (ECG), Holter monitors, and echocardiograms are essential to detect early signs of conduction block or cardiomyopathy.
* **Muscle Biopsy:** Histological examination shows nonspecific myopathic or dystrophic changes, such as variation in muscle fiber size, increased internal nuclei, and focal endomysial fibrosis. Immunohistochemistry is highly diagnostic for the X-linked form, revealing an absence or severe reduction of emerin staining at the nuclear membrane.
* **Genetic Testing:** Molecular genetic testing of the *EMD*, *LMNA*, and *FHL1* genes provides a definitive diagnosis.

#### Management 
There is currently no cure for EDMD. Management is multidisciplinary, focusing on symptomatic support and preventing life-threatening complications:
* **Cardiac Management:** This is the most vital component of patient care. Regular cardiac surveillance is required. The insertion of a cardiac pacemaker or an implantable cardioverter-defibrillator (ICD) is frequently necessary to manage heart block and prevent sudden cardiac death. Antiarrhythmic drugs and standard heart failure medications may also be used.
* **Orthopedic and Physical Therapy:** Stretching, physical therapy, and the use of orthotics help manage contractures and prolong mobility. Surgical release of contractures (e.g., Achilles tendon lengthening) may be performed to improve function.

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
