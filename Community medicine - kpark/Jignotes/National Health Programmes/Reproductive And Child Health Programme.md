---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.5
Date: 2026-06-19
Time: 20:38
video link:
---
# Reproductive and Child Health (RCH) Programme

The Reproductive and Child Health (RCH) approach is based on the concept that people have the ability to reproduce and regulate their fertility, women are able to go through pregnancy and childbirth safely, the outcome of pregnancies is successful in terms of maternal and infant survival, and couples are able to have sexual relations free of the fear of pregnancy and of contracting sexually transmitted diseases.

The evolution of maternal and child health programs in India shifted through various phases before unifying into the RCH approach: Family Planning Programme (1952) $\rightarrow$ Child Survival and Safe Motherhood (CSSM) Programme (1992) $\rightarrow$ RCH Phase-I (1997) $\rightarrow$ RCH Phase-II (2005) $\rightarrow$ RMNCH+A (2013) $\rightarrow$ RMNCAH+N.

## RCH Phase-I

Launched on 15th October 1997, RCH Phase-I replaced the CSSM programme and integrated fertility regulation interventions with maternal and child health, alongside the management of Reproductive Tract Infections (RTI) and Sexually Transmitted Infections (STI).

**Key Approaches:**

- **Target Free Approach (TFA) / Community Needs Assessment Approach (CNAA):** The program marked a paradigm shift from top-down, target-oriented planning to decentralized, demand-driven, and client-centered services based on the actual needs of the community.
- **Differential Approach:** Districts were categorized into Category A (58 districts), Category B (184 districts), and Category C (265 districts) based on Crude Birth Rate (CBR) and female literacy rates to allocate resources appropriately.

**Major Interventions under RCH Phase-I:**

|Program Component|Core Services Provided|
|:--|:--|
|**Essential Obstetric Care**|Early registration of pregnancy (<12 weeks), minimum 3 antenatal check-ups, safe delivery practices, and 3 postnatal check-ups.|
|**Emergency Obstetric Care**|Provision of First Referral Units (FRUs) with emergency obstetric kits and skilled manpower to prevent maternal mortality.|
|**Medical Termination of Pregnancy (MTP)**|Provision of equipment and trained doctors at Primary Health Centres (PHCs) to provide safe abortion services and reduce unsafe abortion mortality.|
|**RTI / STI Control**|Implemented in close collaboration with the National AIDS Control Organization (NACO) to set up clinics at the district level.|
|**Child Health & Survival**|Essential newborn care (resuscitation, preventing hypothermia, exclusive breastfeeding), Universal Immunization, Oral Rehydration Therapy (ORT), and Vitamin A prophylaxis.|

> **Mnemonic to remember RCH Components:** **C**ute **M**others **A**lways **I**nsist **O**n **S**afe **R**eproduction
> 
> - **C**ommunity Needs Assessment Approach (CNAA)
> - **M**aternal & Child Health packages
> - **A**dolescent health
> - **I**mmunization & Improving quality of services
> - **O**bstetric care (Essential & Emergency)
> - **S**afe abortion (MTP services at PHCs)
> - **R**TI / STI control & prevention

## RCH Phase-II

Beginning on 1st April 2005 under the umbrella of the National Rural Health Mission (NRHM), RCH-II aimed to further reduce maternal and child morbidity and mortality, with a heavy emphasis on rural healthcare.

**Core Strategies:**

1. **Essential Obstetric Care:** Emphasized institutional deliveries and ensuring skilled attendance at every birth.
2. **Emergency Obstetric Care (EmOC):** Operationalizing FRUs and establishing 24-hour delivery services at PHCs and Community Health Centres (CHCs).
3. **Strengthening Referral Systems:** Providing referral transport via Panchayats and local self-help groups to assist poor families during obstetric emergencies.
4. **Manpower Development:** Training MBBS doctors in life-saving anesthetic skills and obstetric management skills to combat the shortage of specialists at FRUs.
5. **Infrastructure Upgrades:** Setting up blood storage centers at FRUs.

**The 3 E's of Maternal Mortality Reduction under RCH-II:**

- **E1:** **E**ssential obstetric care for all.
- **E2:** **E**arly detection of complications.
- **E3:** **E**mergency services for those who need it.

**New Initiatives Introduced:**

- **Janani Suraksha Yojana (JSY):** A 100% centrally sponsored conditional cash transfer scheme integrating cash assistance with institutional care to promote safe deliveries.
- **Safe Abortion Services:** Introduction of Manual Vacuum Aspiration (MVA) at primary health centers and medical methods of abortion (Mifepristone + Misoprostol) up to 7 weeks of amenorrhea.
- **Maternal Death Review:** Both facility and community-based audits to find the causes of maternal deaths and improve obstetric quality of care.
- **Village Health and Nutrition Day (VHND):** Organized once a month at Anganwadi centers for ANC/PNC, health education, and immunization.

## Quality Indicators for Monitoring and Evaluation

The success and reach of the RCH program are continually evaluated using monthly health management information system reports. Key performance indicators include:

- Number of ANC cases registered (total and within the first 12 weeks).
- Number of pregnant women who completed at least 3 antenatal check-ups.
- Number of pregnant women receiving 2 doses of Tetanus Toxoid (TT) and under anemia prophylaxis.
- Number of high-risk pregnant women identified and referred.
- Number of deliveries conducted by trained vs. untrained birth attendants.
- Number of women receiving 3 postnatal check-ups.
- Number of newborns with birth weight successfully recorded.
- Number of children fully immunized and any Adverse Events Following Immunization (AEFI).
- Number of RTI/STI cases detected, treated, and referred.
- Number of cases motivated and followed up for contraception.

## Clinical & Epidemiological Relevance

**Couple Protection Rate (CPR):** The RCH-II program set a specific goal of achieving a CPR of 65%. To achieve the demographic target of a Net Reproduction Rate (NRR) of 1, the CPR must be elevated beyond 60% ( >60%).

$$ CPR = \frac{\text{Total no. of Eligible Couples protected}}{\text{Total no. of Eligible Couples in the community}} \times 100 $$

**Maternal Mortality Ratio (MMR):** A primary focus of both RCH and the subsequent RMNCH+A strategy is the drastic reduction of the MMR. If evaluating progress across districts, the absolute difference in expected versus observed rates can be tracked: $\vert \text{Target MMR} - \text{Observed MMR} \vert$.

$$ MMR = \frac{\text{Total maternal deaths in a given period}}{\text{Total live births in the same period}} \times 100,000 $$
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
