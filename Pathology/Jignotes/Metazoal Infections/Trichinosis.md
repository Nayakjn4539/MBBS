---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 310
---

# Trichinosis

**Definition and Etiology**
*   **Trichinosis** is a parasitic disease caused by nematode species of the genus *Trichinella*, most notably **[[Trichinella spiralis]]**. 
*   It is recognized as the most common helminthic disease associated with the development of **[[myocarditis]]**.

**Transmission and Life Cycle**
*   **Mode of Infection:** Humans acquire the infection through the ingestion of encysted larvae found in raw or undercooked meat from infected animals. 
*   **Development in Host:** 
    *   The life cycle initiates in the **human intestine** and ultimately ends within the **skeletal muscle**. Humans act as dead-end hosts for the parasite.
    *   Within the human gut, the ingested larvae mature into adult worms.
    *   The adult worms mate and release new larvae, which subsequently penetrate the intestinal mucosa. 
    *   These new larvae disseminate hematogenously (via the bloodstream) to reach their target tissues, primarily **muscle cells**.

**Pathogenesis and Clinical Features**
*   **Classic Presentation:** The hematogenous dissemination and penetration of muscle cells by the larvae elicit a strong inflammatory and allergic response. Patients classically present with:
    *   **[[Fever]]**
    *   **Myalgias** (muscle pain)
    *   Marked **[[Pulmonary Eosinophilia|eosinophilia]]**
    *   **Periorbital edema**
*   **Severe Complications:** Less commonly, the migrating larvae can lodge in vital organs such as the heart, lungs, and brain. This can lead to severe and potentially fatal conditions, including:
    *   **[[Common Respiratory symptoms#Dyspnea|Dyspnea]]**
    *   **[[Arboviral Encephalitis|Encephalitis]]**
    *   **Cardiac failure** (secondary to **myocarditis**)
*   **Intracellular Parasitism and Encystation:**
    *   Upon reaching **striated skeletal muscle**, the larvae become true intracellular parasites and increase dramatically in size.
    *   The parasite actively modifies the host **muscle cell**, causing it to lose its cross-striations.
    *   The modified host cell gains a **collagenous capsule** and develops a surrounding plexus of new blood vessels, forming a **cell-parasite complex**.
    *   Once encysted, this complex is largely asymptomatic. The worm can persist in this viable state for years before it eventually dies and undergoes **calcification**.

**Morphology**
*   **Sites of Predilection:** *Trichinella spiralis* preferentially encysts in highly active **striated skeletal muscles** that possess the richest blood supply. The most commonly involved muscles include:
    *   **Diaphragm**
    *   **Extra-ocular muscles**
    *   **Laryngeal muscles**
    *   **Deltoid muscle**
    *   **Gastrocnemius muscle**
    *   **Intercostal muscles**
*   **Microscopic Features:**
    *   The encysted, coiled larvae measure approximately 1 mm in length.
    *   They are enclosed within **intracellular membrane-bound vacuoles**.
    *   Surrounding the vacuole is a network of new blood vessels and an **eosinophil-rich mononuclear cell infiltrate**.
    *   This inflammatory infiltrate is most pronounced around dying parasites. 
    *   As the parasites die, they calcify and leave behind characteristic scars that strongly suggest the diagnosis of **trichinosis**.
    *   > [!warning] Diagram Alert
> Microscopic view showing multiple coiled Trichinella spiralis larvae encysted within the cytoplasm of altered skeletal muscle cells, surrounded by an eosinophil-rich inflammatory infiltrate.

**Diagnosis and Immunity**
*   **Serodiagnosis:** The diagnosis is often supported by serological testing to detect antibodies directed against larval antigens.
*   **Immunodominant Antigens:** The larval antigens include an immunodominant carbohydrate epitope known as **tyvelose**.
*   **Protective Immunity:** The antibodies generated against these antigens can reduce the likelihood or severity of reinfection.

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
