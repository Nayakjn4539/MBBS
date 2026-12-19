---
status: pending
tags: []
subject: Community Medicine
topic: INTERNATIONAL HEALTH
up: 471
---

# Voluntary Health Agencies in India

A **Voluntary Health Agency** is defined as an organization that is administered by an autonomous board which holds meetings, collects funds for its support chiefly from private sources and expends money, whether with or without paid workers, in conducting a program directed primarily to furthering public health by providing health services, health education, or by advancing research or legislation for health.

### Functions of Voluntary Health Agencies
The types of services rendered can be remembered using the Mnemonic: **SPEED-GL**

1.  **S**upplementing the work of Government Agencies: Strengthening official work by lending personnel or contributing funds/equipment.
2.  **P**ioneering: Exploring new ways (research) that the government might not yet be ready to undertake (e.g., Family Planning was pioneered by voluntary agencies).
3.  **E**ducation: Health education regarding hygiene, nutrition, and disease prevention.
4.  **E**xperimental/Demonstration: Putting up demonstration projects (e.g., Bore hole latrines demonstration by Rockefeller Foundation).
5.  **D**emonstration (covered above, merged for mnemonic).
6.  **G**uarding the work of Government: Guiding and criticizing government work to ensure standards.
7.  **L**egislation: Mobilizing public opinion to advance health legislation.

---

### Important Voluntary Health Agencies in India

#### 1. Indian Red Cross Society
*   **Established:** 1920.
*   It has a network of over 400 branches across India.
*   **Activities:**
    *   **Relief Work:** Mobilizes resources during natural disasters (floods, earthquakes, droughts) to help victims.
    *   **Milk and Medical Supplies:** Distributes milk powder, medicines, and vitamins to hospitals, dispensaries, and orphanages.
    *   **Armed Forces:** Care for the sick and wounded members of the armed forces. Runs the Red Cross Home in Bangalore for permanently disabled ex-servicemen.
    *   **Maternal and Child Welfare:** Runs maternity and child welfare centers; provides technical advice.
    *   **Blood Bank:** Maintains blood banks and promotes voluntary blood donation.
    *   **First Aid:** St. John Ambulance Association (part of Red Cross) trains personnel in first aid and home nursing.

> **Clinical Relevance:** In emergency medicine and trauma care, the Red Cross is often the first responder providing essential First Aid and blood supply.

#### 2. Hind Kusht Nivaran Sangh
*   **Founded:** 1950 (Headquarters: New Delhi).
*   **Precursor:** British Empire Leprosy Relief Association (BELRA).
*   **Functions:**
    *   Renders financial assistance to [[Leprosy]] homes and clinics.
    *   Health education through publications/posters.
    *   Training of medical workers and physiotherapists.
    *   Publishes the journal "Leprosy in India".

#### 3. Indian Council for Child Welfare (ICCW)
*   **Established:** 1952.
*   **Affiliation:** International Union for Child Welfare.
*   **Functions:** Secures opportunities and facilities for children to develop physically, mentally, and socially in a healthy manner.

#### 4. Tuberculosis Association of India
*   **Formed:** 1939.
*   **Key Activity:** Organizes the **TB Seal Campaign** every year to raise funds.
*   **Functions:** Training of doctors/health visitors, promotion of health education, and management of institutions like the New Delhi Tuberculosis Centre.

#### 5. Bharat Sevak Samaj
*   **Formed:** 1952.
*   **Nature:** Non-political and non-official organization.
*   **Objective:** Helping people achieve health by their own actions.
*   **Key Activity:** Improvement of sanitation in villages.

#### 6. Central Social Welfare Board
*   **Established:** 1953 (Govt. of India initiative).
*   **Functions:** Promoting and setting up voluntary welfare organizations and rendering financial aid to deserving institutions. Initiated "Family and Child Welfare Services" in rural areas.

#### 7. The Kasturba Memorial Fund
*   **Origin:** Created in commemoration of Kasturba Gandhi (died 1944).
*   **Focus:** Improving the lot of women, especially in villages, through Gram Sevikas.

#### 8. Family Planning Association of India (FPAI)
*   **Formed:** 1949 (Headquarters: Mumbai).
*   **Functions:**
    *   Pioneering work in propagating [[Family Planning]] in India.
    *   Running clinics and training doctors/health workers.

#### 9. All India Women's Conference
*   **Established:** 1926.
*   **Nature:** Only women's voluntary welfare organization in the country.
*   **Activities:** Running MCH clinics, milk centers, and adult education centers.

#### 10. The All India Blind Relief Society
*   **Established:** 1946.
*   **Functions:** Coordinates institutions working for the blind and organizes **Eye Relief Camps**.

---

### Professional Bodies
These are voluntary agencies of qualified professionals that conduct conferences, publish journals, and set standards for professional education.
1.  **Indian Medical Association (IMA)**
2.  **All India Dental Association (AIDA)**
3.  **The Trained Nurses Association of India (TNAI)**

---

### Summary Table of Agencies

| Agency | Year Est. | Key Focus/Function |
| :--- | :--- | :--- |
| **Indian Red Cross Society** | 1920 | Disaster relief, Blood banks, First aid |
| **Tuberculosis Association** | 1939 | TB Seal Campaign, Education |
| **Bharat Sevak Samaj** | 1952 | Village Sanitation |
| **Central Social Welfare Board** | 1953 | Grants to voluntary organizations |
| **Hind Kusht Nivaran Sangh** | 1950 | Leprosy control and rehabilitation |
| **Family Planning Assoc. (FPAI)**| 1949 | Family planning advocacy & clinics |
| **Kasturba Memorial Fund** | 1944 | Rural women welfare |

> [!warning] Diagram Alert
> Flowchart showing the diverse functions of Indian Red Cross Society (Peace time vs War time activities)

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
