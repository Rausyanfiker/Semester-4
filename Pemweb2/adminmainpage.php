<?php 

session_start();


if($_SESSION['status']!="sudah_login"){
header("location:login.php");
} 
?>
<!DOCTYPE html>
<html>
<head>
	<title>Halaman Admin</title>
</head>
<body>
	<h1>Yay! Login Succesful <?php echo $_SESSION['username']; ?></h1>

	<br>
	<a href="logout.php">Klik disini untuk logout.</a>
</body>
</html>	