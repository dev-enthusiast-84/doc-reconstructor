import { useRouter } from "next/router";

export default function ReviewPage() {
  const router = useRouter();
  const { id } = router.query;

  return (
    <div>
      <h2>Review Batch {id}</h2>
      <button>Approve</button>
      <button>Reject</button>
    </div>
  );
}