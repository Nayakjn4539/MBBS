---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 90
---

# Spleen Histology

### General Architecture of the [[Spleen]]
The spleen is the largest lymphoid organ in the human body, situated in the upper part of the abdomen. It acts as a blood filter, removing aged or damaged red blood cells while also playing a vital role in generating immune responses. 

> [!warning] Diagram Alert
> transverse section of the spleen showing the dense connective tissue capsule, trabeculae, red pulp with cords of Billroth and sinusoids, white pulp with PALS and Malpighian corpuscles, and the marginal zone

#### Stroma (Supporting Framework)
*   **Capsule**: The entire organ is enclosed by a dense connective tissue capsule. The capsule contains myofibroblasts which can contract to discharge stored blood into the general circulation.
*   **Trabeculae**: Thick connective tissue extensions arising from the capsule penetrate deep into the splenic parenchyma. These septa provide a passageway for the trabecular arteries and trabecular veins. 
*   **Reticular meshwork**: A delicate internal framework formed by reticular cells and reticular fibers (type III collagen) supports the parenchymal cells throughout the organ. 

### Splenic Parenchyma (Splenic Pulp)
Unlike lymph nodes, the spleen does not exhibit a distinct cortex and medulla. Instead, the interior is divided into two functionally and histologically distinct compartments: the white pulp and the red pulp. 

#### 1. White Pulp
The white pulp consists of scattered grayish-white islands of lymphoid tissue dispersed throughout the organ, primarily responsible for the immune responses to blood-borne antigens. 
*   **Periarterial Lymphatic Sheaths (PALS)**: As the trabecular arteries branch and leave the trabeculae, they become central arterioles. The white pulp immediately surrounds these central arterioles to form cylindrical sleeves known as PALS. PALS are thymus-dependent zones populated predominantly by [[T lymphocytes]].
*   **Splenic Nodules (Malpighian corpuscles)**: Upon antigenic stimulation, [[B lymphocytes]] proliferate within the PALS to form localized germinal centers. The formation of these nodules pushes the central arteriole to the periphery, giving it the characteristic histological appearance of an **eccentric arteriole**.

#### 2. Red Pulp
The red pulp constitutes the vast majority of the splenic parenchyma and completely surrounds the white pulp. It filters the blood and removes old or damaged red blood cells.
*   **Cords of Billroth (Splenic Cords)**: These are irregular, anastomosing cords of tissue comprising reticular cells, reticular fibers, [[lymphocytes]], plasma cells, [[macrophages]], and abundant erythrocytes.
*   **Splenic Sinusoids**: Separating the cords of Billroth are dilated vascular channels known as sinusoids.
    *   **Lining**: They are lined by elongated endothelial cells called **stave cells** that run parallel to the vessel's longitudinal axis (resembling the staves of a wooden barrel).
    *   **Structure**: The basal lamina is highly discontinuous, featuring prominent intercellular gaps. This unique structure forces blood cells to squeeze through the slits, allowing macrophages to easily trap and phagocytose inflexible, aged, or damaged cells.

#### 3. Marginal Zone
*   This is the transitional region of red pulp immediately abutting the white pulp.
*   It houses a rich network of blood sinusoids, lymphocytes, macrophages, and numerous antigen-presenting cells (APCs).
*   **Function**: APCs in the marginal zone trap circulating antigens from the blood and present them to the lymphocytes in the white pulp to mount an immune response.

### Splenic Circulation
Blood flow through the spleen is highly specialized for optimal filtration. 

**Mnemonic for Splenic Blood Flow:**
* **S**mart **T**eachers **C**an **P**ass **S**tudents **S**tudying **S**pleens!
* **S**plenic artery ➔ **T**rabecular arteries ➔ **C**entral arterioles ➔ **P**enicillar arterioles ➔ **S**heathed capillaries ➔ **S**inusoids ➔ **S**plenic vein.

1.  **[[Splenic Artery]]** enters at the hilum and branches into **Trabecular Arteries**.
2.  These leave the trabeculae to enter the parenchyma as **Central Arterioles**, enveloped by PALS in the white pulp.
3.  The central arterioles continue into the red pulp, branching into straight **Penicillar Arterioles**.
4.  These transition into **Sheathed Capillaries** (ellipsoids), which are uniquely enveloped by a dense aggregate of macrophages.
5.  **Open Circulation**: In humans, the sheathed capillaries empty their blood directly into the open spaces of the red pulp cords (open circulation).
6.  The blood then filters through the cords of Billroth and squeezes into the **Splenic Sinusoids**.
7.  Blood drains into **Trabecular Veins**, which converge to form the **[[Splenic Vein]]**.

### Comparison of Splenic Pulps

| Feature | White Pulp | Red Pulp |
| :--- | :--- | :--- |
| **Primary Composition** | Lymphoid tissue (T and B cells) | Cords of Billroth and Splenic Sinusoids |
| **Key Structures** | Periarterial Lymphatic Sheaths, Splenic Nodules, Central Arteriole | Macrophage-rich cords, Stave cells |
| **Primary Function** | Immune response to blood-borne antigens | Filtration of blood, removal of senescent RBCs |
| **Color in Fresh State** | Grayish-white | Deep red |

### Functions of the Spleen
*   **Immune Function**: The spleen initiates immune responses by activating lymphocytes through antigen-presenting cells and serves as a major site for T lymphocyte and B lymphocyte proliferation.
*   **Phagocytosis & Filtration**: Macrophages within the red pulp cords and sheathed capillaries destroy old, abnormal, or damaged red blood cells and [[platelets]].
*   **Hematopoiesis**: Functions as a primary blood-forming organ during embryonic life.
*   **Storage**: Stores a small volume of blood and acts as a reservoir for platelets.

### Clinical Anatomy
*   **Splenomegaly**: Enlargement of the spleen, which can occur due to hematological conditions (e.g., sickle cell anemia, thalassemia), immune infections (e.g., malaria, typhoid), malignancies (e.g., leukemia), or conditions increasing venous pressure like [[portal hypertension]] and liver cirrhosis. In congestive splenomegaly, the red pulp becomes severely congested.
*   **[[Splenectomy]]**: Surgical removal of the spleen. It is indicated in severe splenic trauma, specific leukemias, and severe hemolytic anemias. Patients who undergo a splenectomy exhibit a significantly reduced immune response, rendering them highly susceptible to encapsulated bacterial infections.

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
