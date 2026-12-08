# Instructions For Using Blueprints To Process Medical Insurance Claims

In the second flow, we will submit documents that will be processed and the extracted contents stored in an Amazon Bedrock Knowledge Base, to create a Retrieval Augmented Generation (RAG) database.  We will then build a Bedrock Agent to process an insurance claim. The agent will use Generative AI to determine the eligibility of the claim, and update the claims database.

You have now completed the install and setup of the solution to process Insurance Claims. Our deployed solution has the components shown. If you have not completed this step, go back and complete the [Claims Review Bedrock Agent Stack Documentation](https://github.com/aws-solutions-library-samples/guidance-for-multimodal-data-processing-using-amazon-bedrock-data-automation/blob/main/deployment/docs/b_claims_review_01_deploy.md) deployment guide before proceeding. 

<img alt="Claims review architecture: S3, Bedrock Data Automation, Bedrock Agent, Knowledge Base, Aurora" src="../../assets/architectures/b_claims_review_architecture.png" width="800" />


Amazon Bedrock Data Automation (BDA) is a generative AI-powered capability of Amazon Bedrock that is designed to help you automate your end-to-end Intelligent Document Processing (IDP) workflows quickly, accurately and at scale. A blueprint is a structural representation of your desired output for a specific document type (for example, invoices, driver's licenses or IRS form 1099-INT). We then feed new unseen documents into the solution, for BDA to detect the document type, apply the correct blueprint and send the extracted results for downstream processing.

## Adding Content to the Insurance EoC Knowledge Base
We now need to populate the knowledge base with the content from our claims Evidence of Coverage documents. There are sample documents available in the path `assets/data/claims_review/eoc`.  We can use the claims-cli command-line interface to add these documents to the claims EoC knowledge base.

More details - [Sync your data with your Amazon Bedrock knowledge base][Sync_your_data_with_your_Amazon_Bedrock_knowledge_base]


> [!Note]
>Before continuing: 
1. Ensure you are in the root directory of this repository which is `guidance-for-multimodal-data-processing-using-amazon-bedrock-data-automation`
2. Ensure you have the python virtual environment still active. See [Create and activate a virtual environment](./b_claims_review_01_deploy.md#create_venv)

Run the following commands to add each of the EoC documents to Amazon S3 and start the ingestion process
```
 ./claims-cli.sh upload-eoc-document --file assets/data/claims_review/eoc/Evidence_of_Coverage_-_AnyHealth_Standard.pdf
 ./claims-cli.sh upload-eoc-document --file assets/data/claims_review/eoc/Evidence_of_Coverage_-_AnyHealth_Plus.pdf
 ./claims-cli.sh upload-eoc-document --file assets/data/claims_review/eoc/Evidence_of_Coverage_-_AnyHealth_Premium.pdf
```

The output shows the Ingestion process starting and completing.
![Terminal output showing document upload, datasource sync, and two ingestion jobs COMPLETE][screenshot_claims_eoc_ingestion]

## Accessing the Insurance EoC Knowledge Base

In this step, use the [Amazon Bedrock console](https://console.aws.amazon.com/bedrock) to view and access the Insurance EoC Knowledge Base and to issue prompts.

1. Open the Amazon Bedrock Console and choose `Knowledge Bases` under `Builder Tools` in the sidebar to navigate to the Knowledge Bases view
![Bedrock console navigation pane with Knowledge Bases circled under Builder tools][screenshot_view_kb]

2. In the Knowledge Bases view, select the Knowledge Base named `claims-eoc-kb` and choose `Test Knowledge Base`
![Knowledge Bases page listing claims-eoc-kb as Available, Test Knowledge Base button highlighted][screenshot_test_kb]

3. In the `Test Knowledge Base` pane on the right side of the page, Choose Select model, select a model of choice from the available models and Choose Apply.

> [!Note]
> Choose the model of your choice and follow the model provider's Acceptable Use Policy. Results will vary based on the foundational model chosen
![Select model dialog with Amazon Nova Pro and the US Nova Pro inference profile chosen][screenshot_select_model]


4. With the model selected, we are ready to test our Claims Evidence of Coverage knowledge base. You can ask a question in natural language to retrieve relevant response. For example

 ```
  What are the treatments covered under the Premium Plan?
 ```
![Test Knowledge Base panel using Nova Pro with a question about treatments covered under the Premium Plan][screenshot_ask_kb]

5. The Knowledge base retrieves the relevant EoC document for the Premium plan and responds to the question

    ![Test Knowledge Base response listing mental health treatments covered under the Premium Plan][screenshot_kb_response]


## Processing a Medical Insurance Claim

We will now submit a new medical insurance claim to BDA. BDA will process the insurance claim, and check for coverage against the EoC documents in the Knowledge Base. 

We can use the claims-cli again to do this. A few sample claims forms are available in `assets/data/claims_review/cms_1500`

1. Upload a claim form using the cli. Keep a note of the `claim-reference-id` in the output 
 ```
 ./claims-cli.sh submit-claim --file assets/data/claims_review/cms_1500/sample1_cms-1500-P.pdf 

 ```
When the form is successfully uploaded, the cli outputs a success message with a unique `claim reference id`

![Terminal output: claim form submitted, with the claim reference redacted][screenshot_claim_submitted]

2. Wait for a few minutes and check the claim output using the cli.<a name=step2_claimreview></a>
 Keep a note of the `claim-reference-id` in the output 
  
  ```bash
  ./claims-cli.sh view-claim-output --claim-reference-id <<claim_reference_id_from_step1_output>>
  ```
An example output (screenshot below) of the command lists the summary of the automated review performed by the Bedrock Agent


> [!Note]
> Results will vary based on the foundational model chosen

![Terminal output of the claim review summary for FakeHealth Plus with status ADJUDICATOR_REVIEW][screenshot_claims_review_output]


 3. We can also look at available claim reference ids using the cli

  ```bash
 ./claims-cli.sh list-claims

  ```

## Viewing Logs and Troubleshooting

### Error: Claim output not found for claim reference ID: <<claim_reference_id>>. Please try again later when trying to view claim output in [Step 2](#step2_claimreview)
This means an error in the claims review process. We can look at CloudWatch Logs to identify the root cause of the error

1. View and analyse log stream for the BDA invoke automation AWS Lambda function for any errors
2. View and analyse log stream logs for the BDA invoke claim verification Lambda function for any errors
3. View and analyse log stream logs for the Bedrock Agent Actions Lambda function for any errors




[Sync_your_data_with_your_Amazon_Bedrock_knowledge_base]: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-data-source-sync-ingest.html

[screenshot_select_model]: ../../assets/screenshots/claims_review_docs/select-model-v2.jpg
[screenshot_ask_kb]: ../../assets/screenshots/claims_review_docs/ask-kb.jpg
[screenshot_test_kb]: ../../assets/screenshots/claims_review_docs/test-kb.jpg
[screenshot_kb_response]: ../../assets/screenshots/claims_review_docs/KB-result.jpg
[screenshot_view_kb]: ../../assets/screenshots/claims_review_docs/open-kb-view.jpg
[screenshot_claim_submitted]: ../../assets/screenshots/claims_review_docs/claimsubmission-output.jpg
[screenshot_claim_eoc_ingestion]: ../../assets/screenshots/claims_review_docs/claim-eoc-ingestion.jpg
[screenshot_claims_review_output]: ../../assets/screenshots/claims_review_docs/claims_review_output.jpg
[screenshot_claims_eoc_ingestion]: ../../assets/screenshots/claims_review_docs/claim-eoc-ingestion.jpg
